"""Microscope objective for a close object, 13 elements, 10.15 mm, magnification 2.04, NA 0.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.51  # no value depends on it
DISTANCE = 3.9975  # of the object

ROWS = [  # radius, thickness, index
    (-10.0, 5.0, 2.001),  # 1
    (14.403, 4.74, 1.90366),
    (-10.848, 0.13, None),
    (19.239, 3.06, 1.84666),
    (-35.634, 2.85, None),  # 5
    (11.706, 2.97, 1.497),
    (-23.462, 1.87, 1.72916),
    (-10.0, 0.5, 1.76182),
    (8.807, 2.18, None),
    (INF, 0.1, None),  # 10
    (160.537, 0.5, 1.84666),
    (7.0, 2.91, 1.6516),
    (-17.489, 0.1, None),
    (6.83, 3.73, 1.497),
    (-12.198, 0.82, None),  # 15
    (-8.988, 2.29, 1.72825),
    (8.015, 2.84, None),
    (30.017, 3.0, 1.84666),
    (-9.829, 4.23, None),
    (-6.731, 0.5, 1.43875),  # 20
    (7.361, 0.72, None),
    (7.764, 5.0, 2.001),
    (17.906, 4.14, None),
    (INF, 0.38, 1.5164),
    (INF, 0.45, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151937B2/table-90")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[1]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)]))
radius, thickness, index = ROWS[3]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)]))
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)]))
radius, thickness, index = ROWS[6]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)]))
radius, thickness, index = ROWS[7]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
radius, thickness, index = ROWS[10]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)]))
radius, thickness, index = ROWS[11]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)]))
radius, thickness, index = ROWS[13]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)]))
radius, thickness, index = ROWS[15]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)]))
radius, thickness, index = ROWS[17]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)]))
radius, thickness, index = ROWS[19]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)]))
radius, thickness, index = ROWS[21]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)]))
print(json.dumps(out))
