from iocx_plugin_template.plugin import Plugin

def run(text):
    plugin = Plugin()
    return plugin.detect(text, ctx=None)

def test_get_plugin_structure():
    plugin = Plugin()

    assert hasattr(plugin, "metadata")
    assert hasattr(plugin.metadata, "name")
    assert hasattr(plugin.metadata, "id")
    assert hasattr(plugin.metadata, "version")
    assert hasattr(plugin.metadata, "description")
    assert hasattr(plugin.metadata, "author")
    assert hasattr(plugin.metadata, "capabilities")
    assert hasattr(plugin.metadata, "iocx_min_version")

    assert(plugin.metadata.capabilities == ["detector"])


def test_example_detector():
    text = "This sample contains MUTEX artifact."
    results = run(text)

    assert len(results) == 1
    assert any(r.category == "mutex.pattern" for r in results["mutex.pattern"])
