import esphome.codegen as cg
from esphome.components import switch
import esphome.config_validation as cv
from esphome.const import CONF_ID, ENTITY_CATEGORY_DIAGNOSTIC
from . import CONF_SATELLITE1_RADAR_ID, Satellite1Radar, satellite1_radar_ns

Satellite1RadarSwitch = satellite1_radar_ns.class_("Satellite1RadarSwitch", switch.Switch)

DEPENDENCIES = ["satellite1_radar"]
CONF_TUNER = "tuner"
CONFIG_SCHEMA = cv.Schema({
    cv.GenerateID(CONF_ID): cv.declare_id(cg.EntityBase),
    cv.GenerateID(CONF_SATELLITE1_RADAR_ID): cv.use_id(Satellite1Radar),
    cv.Optional(CONF_TUNER): switch.switch_schema(Satellite1RadarSwitch, entity_category=ENTITY_CATEGORY_DIAGNOSTIC, icon="mdi:tune-vertical"),
})

async def to_code(config):
    entities = switch.sub_switches(config)
    await entities(CONF_TUNER, None)
