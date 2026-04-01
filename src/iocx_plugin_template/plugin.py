from __future__ import annotations
from typing import Iterable, Dict, Any
from iocx.plugins.api import IOCXPlugin
from iocx.plugins.metadata import PluginMetadata
from iocx.models import Detection, PluginContext


# Adjust these types to match the iocx plugin API in your core project.
# This is intentionally minimal and illustrative.

PLUGIN_NAME = "iocx-plugin-template"
PLUGIN_VERSION = "0.1.0"

class Plugin(PluginContext):
    metadata = PluginMetadata(
        id=PLUGIN_NAME,
        name="Template plugin",
        version=PLUGIN_VERSION,
        description="Boilerplate code for creating your first plugin",
        author="MalX Labs",
        capabilities=["detector"],
        iocx_min_version="0.4.0",
    )

    def detect(self, text: str, ctx: PluginContext):
        """
        Example detector function.

        Replace this with your own logic. It should return a list of Detections
        e.g. {"type": "mutex", "value": "..."} or whatever your engine expects.
        """
        # Dummy example: detect the word "MUTEX" as a fake IOC.
        values = []
        if "MUTEX" in text:
            values.append(
                Detection(
                    value="MUTEX",
                    start=21,
                    end=25,
                    category="mutex.pattern",
                )
            )
        return {
            "mutex.pattern": values,
        }
