"""Zoom lens, 8 elements, 36 to 67.96 mm, f/3.95 to 7.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.0, 10.827991),
    2: (6.14, 22.887647),
    3: (3.5, 38.41646),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.715, 1.95, 1.72),  # 1
        (37.143, 1.24, None),
        (-15.874, 0.8, 1.7725),
        (-139.04, 3.53, None),
        (108.232, 0.8, 1.834),  # 5
        (12.988, 3.01, 1.56883),
        (-22.963, 0.2, None),
        (25.146, 1.56, 1.48749),
        (-19.326, d9, None),
        (71.104, 3.77, 1.5927),  # 10
        (-16.474, 0.35, None),
        (-22.585, 1.2, 1.7725),
        (138.109, 3.61, None),
        (-11.795, 1.3, 1.8042),
        (-73.496, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381270A/example-3")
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
