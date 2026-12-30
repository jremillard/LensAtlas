"""Television zoom lens with parallel light paths in the color prism, f = 13.8 to 39.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.69  # no value depends on it

POSITIONS = {  # d5, d10, d12
    1: (1.791, 15.056, 4.7604),
    2: (10.462, 9.92, 1.2352),
    3: (15.599, 1.243, 4.7604),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (103.69299, 2.0, 1.80518),  # 1
        (36.80299, 7.44, 1.58913),
        (-90.86301, 0.12, None),
        (27.11501, 4.4, 1.58913),
        (96.972, d5, None),  # 5
        (-921.15894, 0.9, 1.62299),
        (11.497, 3.38, None),
        (-18.12801, 0.9, 1.51633),
        (15.921, 2.63, 1.80518),
        (76.146, d10, None),  # 10
        (34.963, 2.56, 1.58913),
        (-69.15401, d12, None),
        (INF, 7.5, 1.51633),
        (INF, 2.5, None),
        (INF, 4.71, None),  # 15
        (-13.78925, 1.2, 1.72916),
        (69.4698, 2.0, 1.7552),
        (-44.74146, 9.2, None),
        (-148.54586, 3.5, 1.60311),
        (-23.68433, 0.2, None),  # 20
        (99.1543, 1.2, 1.84666),
        (22.4088, 5.0, 1.617),
        (-51.37389, 0.2, None),
        (25.28543, 3.0, 1.56873),
        (222.13584, 2.0, None),  # 25
        (INF, 32.0, 1.6825),
        (INF, 1.0, None),
        (INF, 8.25, 1.51633),
        (INF, 4.600866, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4444472A/table-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
