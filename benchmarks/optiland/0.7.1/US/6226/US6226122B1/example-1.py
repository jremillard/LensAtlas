"""Zoom lens, 7 elements, 61.55 to 175.17 mm, f/4.3 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d11, d13
    1: (25.38, 65.47, 10.67, 11.358708),
    2: (50.92, 30.56, 20.03, 11.364395),
    3: (76.47, 1.62, 23.42, 11.365723),
}


def rows(d3, d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (112.526, 5.98, 1.51633),  # 1
        (-78.491, 1.9, 1.60342),
        (-348.351, d3, None),
        (-89.765, 1.2, 1.72342),
        (23.994, 4.43, 1.84666),  # 5
        (60.816, d6, None),
        (54.304, 4.05, 1.72342),
        (-214.784, 3.48, None),
        (28.962, 2.0, 1.84666),
        (17.74, 5.69, 1.48749),  # 10
        (48.67, d11, None),
        (INF, 80.0, 1.56833),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226122B1/example-1")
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
