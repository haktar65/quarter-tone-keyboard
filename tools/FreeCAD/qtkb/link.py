"""Refresh configured FreeCAD links from their source objects."""

import FreeCAD as App

from .transaction import get_document, transactional


def _configuration_properties(obj):
    return {
        name: obj.getTypeIdOfProperty(name)
        for name in obj.PropertiesList
        if obj.getGroupOfProperty(name).startswith("Configuration (")
    }


def _check_copy_dependencies(link):
    group = link.LinkCopyOnChangeGroup
    if group is None:
        return
    members = set(group.ElementList)
    allowed = members | {group, link}
    for member in members:
        external = [obj for obj in member.InList if obj not in allowed]
        if external:
            raise RuntimeError(
                f"The old copy {member.Name} is referenced outside its copy group: "
                + ", ".join(obj.Name for obj in external)
            )


@transactional("Refresh configured link")
def refresh(link_name, source=None, document=None, source_document=None):
    """Reconnect a link to its source and retain compatible configuration."""
    document = get_document(document)
    link = document.getObject(link_name)
    if link is None:
        matches = [
            obj for obj in document.Objects
            if obj.TypeId == "App::Link" and obj.Label == link_name
        ]
        if len(matches) > 1:
            raise ValueError(f"App::Link label is ambiguous: {link_name}")
        if matches:
            link = matches[0]
    if link is None or link.TypeId != "App::Link":
        raise ValueError(f"App::Link not found: {link_name}")
    if link.LinkCopyOnChange == "Disabled":
        raise ValueError("The link does not have Copy on Change enabled.")
    if isinstance(source, str):
        if isinstance(source_document, str):
            documents = App.listDocuments()
            source_doc = documents.get(source_document)
            if source_doc is None:
                matches = [doc for doc in documents.values() if doc.Label == source_document]
                if len(matches) > 1:
                    raise ValueError(f"Source document label is ambiguous: {source_document}")
                source_doc = matches[0] if matches else None
            if source_doc is None:
                raise ValueError(f"Source document not found: {source_document}")
        else:
            source_doc = source_document or document
        source_name = source
        source = source_doc.getObject(source_name)
        if source is None:
            matches = [obj for obj in source_doc.Objects if obj.Label == source_name]
            if len(matches) > 1:
                raise ValueError(f"Source object label is ambiguous: {source_name}")
            source = matches[0] if matches else None
        if source is None:
            raise ValueError(f"Source object not found: {source_name}")
    elif source_document is not None:
        raise ValueError("source_document requires a source name or label.")
    elif source is None:
        source = link.LinkCopyOnChangeSource
    if source is None or not source.isValid():
        raise ValueError("The link has no valid source object; pass the original object with source=.")
    group = link.LinkCopyOnChangeGroup
    if source == link or (group is not None and source in group.ElementList):
        raise ValueError(
            f"Source {source.Document.Name}#{source.Name} ({source.Label}) is the link "
            "or part of its old copy group. Pass the original object explicitly with source=."
        )
    _check_copy_dependencies(link)

    old_properties = _configuration_properties(link)
    source_properties = {
        name: source.getTypeIdOfProperty(name)
        for name in source.PropertiesList
        if "CopyOnChange" in source.getPropertyStatus(name)
    }
    expressions = dict(link.ExpressionEngine)
    compatible = {
        name: getattr(link, name)
        for name, property_type in old_properties.items()
        if source_properties.get(name) == property_type
    }
    removed = sorted(set(old_properties) - set(compatible))
    previous_mode = link.LinkCopyOnChange

    link.LinkCopyOnChange = "Disabled"
    document.recompute()
    link.setLink(source)
    link.LinkCopyOnChangeSource = source
    link.LinkCopyOnChange = previous_mode
    document.recompute()

    skipped = []
    for name, value in compatible.items():
        if name not in link.PropertiesList:
            skipped.append(name)
            continue
        expression = expressions.get(name, expressions.get("." + name))
        try:
            if expression is not None:
                link.setExpression(name, expression)
                document.recompute()
                if "Invalid" in link.State:
                    link.setExpression(name, None)
                    document.recompute()
                    skipped.append(name)
            else:
                setattr(link, name, value)
        except (ValueError, TypeError, RuntimeError):
            skipped.append(name)

    return {"link": link.Name, "removed": removed, "skipped": sorted(skipped)}