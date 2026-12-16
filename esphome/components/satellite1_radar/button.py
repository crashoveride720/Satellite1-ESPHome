import esphome.codegen as cg
from esphome.components import button
import esphome.config_validation as cv
from esphome.const import CONF_ID, ENTITY_CATEGORY_DIAGNOSTIC
from . import CONF_SATELLITE1_RADAR_ID, Satellite1Radar, satellite1_radar_ns

Satellite1RadarButton = satellite1_radar_ns.class_("Satellite1RadarButton", button.Button)

DEPENDENCIES = ["satellite1_radar"]
CONF_FACTORY_RESET = "factory_reset"
CONF_RESTART_RADAR = "restart_radar"
CONF_QUERY_PARAMS = "query_params"

CONFIG_SCHEMA = cv.Schema({
    cv.GenerateID(CONF_ID): cv.declare_id(cg.EntityBase),
    cv.GenerateID(CONF_SATELLITE1_RADAR_ID): cv.use_id(Satellite1Radar),
    cv.Optional(CONF_FACTORY_RESET): button.button_schema(Satellite1RadarButton, entity_category=ENTITY_CATEGORY_DIAGNOSTIC, icon="mdi:factory"),
    cv.Optional(CONF_RESTART_RADAR): button.button_schema(Satellite1RadarButton, entity_category=ENTITY_CATEGORY_DIAGNOSTIC, icon="mdi:restart"),
    cv.Optional(CONF_QUERY_PARAMS): button.button_schema(Satellite1RadarButton, entity_category=ENTITY_CATEGORY_DIAGNOSTIC, icon="mdi:database-refresh"),
})

async def to_code(config):
    entities = button.sub_buttons(config)
    await entities(CONF_FACTORY_RESET, None)
    await entities(CONF_RESTART_RADAR, None)
    await entities(CONF_QUERY_PARAMS, None)
