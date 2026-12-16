import esphome.codegen as cg
from esphome.components import sensor
import esphome.config_validation as cv
from esphome.const import (
    CONF_ID, DEVICE_CLASS_DISTANCE, DEVICE_CLASS_ILLUMINANCE,
    ENTITY_CATEGORY_DIAGNOSTIC, STATE_CLASS_MEASUREMENT,
    UNIT_CENTIMETER, UNIT_LUX, UNIT_PERCENT,
)
from .. import CONF_SATELLITE1_RADAR_ID, Satellite1Radar

DEPENDENCIES = ["satellite1_radar"]
CONF_MOVING_DISTANCE = "moving_distance"
CONF_STILL_DISTANCE = "still_distance"
CONF_MOVING_ENERGY = "moving_energy"
CONF_STILL_ENERGY = "still_energy"
CONF_DETECTION_DISTANCE = "detection_distance"
CONF_ILLUMINANCE = "illuminance"
CONF_TARGETS_TOTAL = "targets_total"
CONF_TARGETS_STILL = "targets_still"
CONF_TARGETS_MOVING = "targets_moving"

CONFIG_SCHEMA = cv.Schema({
    cv.GenerateID(CONF_ID): cv.declare_id(cg.EntityBase),
    cv.GenerateID(CONF_SATELLITE1_RADAR_ID): cv.use_id(Satellite1Radar),
    cv.Optional(CONF_MOVING_DISTANCE): sensor.sensor_schema(
        device_class=DEVICE_CLASS_DISTANCE, unit_of_measurement=UNIT_CENTIMETER,
        state_class=STATE_CLASS_MEASUREMENT, accuracy_decimals=0),
    cv.Optional(CONF_STILL_DISTANCE): sensor.sensor_schema(
        device_class=DEVICE_CLASS_DISTANCE, unit_of_measurement=UNIT_CENTIMETER,
        state_class=STATE_CLASS_MEASUREMENT, accuracy_decimals=0),
    cv.Optional(CONF_MOVING_ENERGY): sensor.sensor_schema(
        entity_category=ENTITY_CATEGORY_DIAGNOSTIC, unit_of_measurement=UNIT_PERCENT,
        state_class=STATE_CLASS_MEASUREMENT, accuracy_decimals=0),
    cv.Optional(CONF_STILL_ENERGY): sensor.sensor_schema(
        entity_category=ENTITY_CATEGORY_DIAGNOSTIC, unit_of_measurement=UNIT_PERCENT,
        state_class=STATE_CLASS_MEASUREMENT, accuracy_decimals=0),
    cv.Optional(CONF_DETECTION_DISTANCE): sensor.sensor_schema(
        entity_category=ENTITY_CATEGORY_DIAGNOSTIC, device_class=DEVICE_CLASS_DISTANCE,
        unit_of_measurement=UNIT_CENTIMETER, state_class=STATE_CLASS_MEASUREMENT,
        accuracy_decimals=0),
    cv.Optional(CONF_ILLUMINANCE): sensor.sensor_schema(
        entity_category=ENTITY_CATEGORY_DIAGNOSTIC, device_class=DEVICE_CLASS_ILLUMINANCE,
        unit_of_measurement=UNIT_LUX, state_class=STATE_CLASS_MEASUREMENT),
    cv.Optional(CONF_TARGETS_TOTAL): sensor.sensor_schema(state_class=STATE_CLASS_MEASUREMENT, accuracy_decimals=0),
    cv.Optional(CONF_TARGETS_STILL): sensor.sensor_schema(state_class=STATE_CLASS_MEASUREMENT, accuracy_decimals=0),
    cv.Optional(CONF_TARGETS_MOVING): sensor.sensor_schema(state_class=STATE_CLASS_MEASUREMENT, accuracy_decimals=0),
})

async def to_code(config):
    hub = await cg.get_variable(config[CONF_SATELLITE1_RADAR_ID])
    entities = sensor.sub_sensors(config)
    await entities(CONF_MOVING_DISTANCE, hub.set_moving_distance_sensor)
    await entities(CONF_STILL_DISTANCE, hub.set_still_distance_sensor)
    await entities(CONF_MOVING_ENERGY, hub.set_moving_energy_sensor)
    await entities(CONF_STILL_ENERGY, hub.set_still_energy_sensor)
    await entities(CONF_DETECTION_DISTANCE, hub.set_detection_distance_sensor)
    await entities(CONF_ILLUMINANCE, hub.set_illuminance_sensor)
    await entities(CONF_TARGETS_TOTAL, hub.set_target_count_sensor)
    await entities(CONF_TARGETS_STILL, hub.set_still_target_count_sensor)
    await entities(CONF_TARGETS_MOVING, hub.set_moving_target_count_sensor)
