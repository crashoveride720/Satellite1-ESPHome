import esphome.codegen as cg
from esphome.components import binary_sensor
import esphome.config_validation as cv
from esphome.const import CONF_ID, DEVICE_CLASS_OCCUPANCY
from .. import CONF_SATELLITE1_RADAR_ID, Satellite1Radar

DEPENDENCIES = ["satellite1_radar"]
CONF_PRESENCE = "presence"
CONFIG_SCHEMA = cv.Schema({
    cv.GenerateID(CONF_ID): cv.declare_id(cg.EntityBase),
    cv.GenerateID(CONF_SATELLITE1_RADAR_ID): cv.use_id(Satellite1Radar),
    cv.Optional(CONF_PRESENCE): binary_sensor.binary_sensor_schema(device_class=DEVICE_CLASS_OCCUPANCY),
})

async def to_code(config):
    hub = await cg.get_variable(config[CONF_SATELLITE1_RADAR_ID])
    entities = binary_sensor.sub_binary_sensors(config)
    await entities(CONF_PRESENCE, hub.set_presence_binary_sensor)
