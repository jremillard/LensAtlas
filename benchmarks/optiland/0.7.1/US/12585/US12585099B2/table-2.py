"""Microscope objective, 12 elements, 6.008 mm, f/2.009. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 2.99054

ROWS = [  # radius, thickness, index
    (INF, -41.127, None),  # 1
    (-1122.641, 4.125, 1.755),
    (5.017, 0.0, None),
    (5.017, 1.008, 1.9229),
    (7.567, 27.273, None),  # 5
    (44.391, 1.808, 1.5691),
    (-38.067, 0.0, None),
    (-38.067, 1.0, 1.713),
    (18.045, 0.0, None),
    (18.045, 5.912, 1.5503),  # 10
    (-19.506, 0.001, None),
    (INF, 4.843, None),  # 12: stop
    (61.449, 14.0, 1.437),
    (-32.584, 0.0, None),
    (-32.584, 5.469, 1.7433),  # 15
    (24.331, 0.0, None),
    (24.331, 2.907, 1.437),
    (-59.529, 1.041, None),
    (23.844, 2.424, 1.4378),
    (-21.078, 0.0, None),  # 20
    (-21.078, 11.0, 1.8348),
    (-76.742, 4.028, None),
    (96.931, 2.134, 1.5928),
    (-100.968, 1.28, None),
    (17.073, 4.368, 1.6921),  # 25
    (85.232, 14.474, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12585099B2/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)]))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)]))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)]))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)]))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)]))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)]))
radius, thickness, index = ROWS[16]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)]))
radius, thickness, index = ROWS[18]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)]))
radius, thickness, index = ROWS[20]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)]))
radius, thickness, index = ROWS[22]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)]))
radius, thickness, index = ROWS[24]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)]))
lens = build(ROWS, angle=2.315)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
