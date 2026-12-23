"""Scene rapide personalizzate: nome, icona e azione per tutte e cinque."""
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.aurora_glass.const import DOMAIN
from custom_components.aurora_glass.editor import SCENES_SCHEMA, async_setup_editor
from custom_components.aurora_glass.helpers import build_card_config


def test_scene_personalizzate():
    sc = SCENES_SCHEMA({"morning_name": " Sveglia ", "morning": ["light.a"], "night": ["script.notte"],
                        "night_icon": "mdi:bed", "away_name": "Ferie", "away_sub": "Tutto spento"})
    out = {s["id"]: s for s in build_card_config({"rooms": [], "devices": {}, "scenes": sc})["scenes"]}
    assert out["morning"] == {"id": "morning", "lights": ["light.a"], "name": "Sveglia"}
    assert out["night"] == {"id": "night", "entity": "script.notte", "alarm": None, "icon": "mdi:bed"}
    assert out["away"] == {"id": "away", "alarm": None, "name": "Ferie", "sub": "Tutto spento"}
    assert "cinema" not in out


async def test_salvataggio_descrizione_e_ordine(hass, hass_ws_client):
    """Giro completo: salvataggio dall'editor, rilettura e configurazione della scheda."""
    entry = MockConfigEntry(domain=DOMAIN, data={"name": "Aurora"}, options={"scenes": {}})
    entry.add_to_hass(hass)
    async_setup_editor(hass)
    client = await hass_ws_client(hass)
    scenes = {"night_sub": "A nanna", "order": ["away", "night"]}
    await client.send_json({"id": 1, "type": "aurora_glass/config/save", "entry_id": entry.entry_id,
                            "rooms": [{"name": "Salotto", "lights": []}], "devices": {}, "scenes": scenes})
    assert (await client.receive_json())["success"]
    await client.send_json({"id": 2, "type": "aurora_glass/config", "entry_id": entry.entry_id})
    saved = (await client.receive_json())["result"]["scenes"]
    assert saved["night_sub"] == "A nanna" and saved["order"] == ["away", "night"]
    out = {s["id"]: s for s in build_card_config(dict(entry.options), entry.entry_id)["scenes"]}
    assert out["night"]["sub"] == "A nanna" and out["night"]["order"] == 1 and out["away"]["order"] == 0
