"""Microscope objective for a close object, 12 elements, 6.29 mm, magnification 4.09, NA 0.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.31  # no value depends on it
DISTANCE = 1.0009  # of the object

ROWS = [  # radius, thickness, index
    (-10.0, 5.49, 2.001),  # 1
    (-61.066, 3.34, 1.84666),
    (-6.934, 0.1, None),
    (78.347, 5.54, 1.84666),
    (-39.821, 0.1, None),  # 5
    (11.573, 2.73, 1.497),
    (43.659, 0.1, None),
    (14.32, 4.05, 1.6968),
    (-10.443, 0.5, 1.72151),
    (7.76, 2.8, None),  # 10
    (INF, 0.1, None),
    (64.9, 0.5, 1.84666),
    (7.618, 3.08, 1.59522),
    (-124.496, 0.1, None),
    (14.276, 2.92, 1.497),  # 15
    (-29.492, 17.45, None),
    (35.576, 8.57, 1.497),
    (10.934, 6.6, None),
    (22.042, 2.17, 1.84666),
    (-346.488, 0.1, None),  # 20
    (10.303, 9.0, 2.001),
    (5.0, 4.0, None),
    (INF, 0.3, 1.5164),
    (INF, 0.36, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151937B2/table-92")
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
radius, thickness, index = ROWS[7]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
radius, thickness, index = ROWS[8]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)]))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)]))
radius, thickness, index = ROWS[12]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)]))
radius, thickness, index = ROWS[14]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)]))
radius, thickness, index = ROWS[16]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)]))
radius, thickness, index = ROWS[18]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)]))
radius, thickness, index = ROWS[20]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)]))
print(json.dumps(out))
