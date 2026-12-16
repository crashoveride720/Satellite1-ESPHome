import esphome.codegen as cg
from esphome.components import text_sensor
import esphome.config_validation as cv
from esphome.const import CONF_ID, ENTITY_CATEGORY_DIAGNOSTIC
from .. import CONF_SATELLITE1_RADAR_ID, Satellite1Radar

DEPENDENCIES = ["satellite1_radar"]
CONF_RADAR_TYPE = "radar_type"
CONF_FIRMWARE = "firmware"
CONF_TARGET_STATE = "target_state"
CONF_ZONE_1 = "zone_1"
CONF_ZONE_2 = "zone_2"
CONF_ZONE_3 = "zone_3"

CONFIG_SCHEMA = cv.Schema({
    cv.GenerateID(CONF_ID): cv.declare_id(cg.EntityBase),
    cv.GenerateID(CONF_SATELLITE1_RADAR_ID): cv.use_id(Satellite1Radar),
    cv.Optional(CONF_RADAR_TYPE): text_sensor.text_sensor_schema(entity_category=ENTITY_CATEGORY_DIAGNOSTIC, icon="mdi:radar"),
    cv.Optional(CONF_FIRMWARE): text_sensor.text_sensor_schema(entity_category=ENTITY_CATEGORY_DIAGNOSTIC, icon="mdi:chip"),
    cv.Optional(CONF_TARGET_STATE): text_sensor.text_sensor_schema(icon="mdi:motion-sensor"),
    cv.Optional(CONF_ZONE_1): text_sensor.text_sensor_schema(icon="mdi:motion-sensor"),
    cv.Optional(CONF_ZONE_2): text_sensor.text_sensor_schema(icon="mdi:motion-sensor"),
    cv.Optional(CONF_ZONE_3): text_sensor.text_sensor_schema(icon="mdi:motion-sensor"),
})

async def to_code(config):
    hub = await cg.get_variable(config[CONF_SATELLITE1_RADAR_ID])
    entities = text_sensor.sub_text_sensors(config)
    await entities(CONF_RADAR_TYPE, hub.set_radar_type_text_sensor)
    await entities(CONF_FIRMWARE, hub.set_firmware_text_sensor)
    await entities(CONF_TARGET_STATE, hub.set_target_state_text_sensor)
    await entities(CONF_ZONE_1, hub.set_zone_1_text_sensor)
    await entities(CONF_ZONE_2, hub.set_zone_2_text_sensor)
    await entities(CONF_ZONE_3, hub.set_zone_3_text_sensor)
