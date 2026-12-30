"""Zoom lens, 15 elements, 52.01 to 194 mm, f/2.9 to 5.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d26
    1: (3.8, 30.96, 36.896509),
    2: (11.59, 23.16, 44.218466),
    3: (24.71, 10.04, 66.061479),
    4: (31.42, 3.33, 87.001307),
}


def rows(d5, d12, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (90.698, 2.89, 1.48749),  # 1
        (145.567, 0.1, None),
        (120.944, 1.2, 1.6398),
        (43.381, 9.73, 1.48749),
        (-138.37, d5, None),  # 5
        (-201.499, 1.2, 1.618),
        (19.335, 9.58, 1.6398),
        (-64.384, 0.12, None),
        (-75.274, 1.3, 1.7725),
        (63.62, 4.15, None),  # 10
        (-31.785, 1.11, 1.6223),
        (-112.736, d12, None),
        (175.956, 1.2, 1.7618),
        (32.036, 5.58, 1.618),
        (-82.062, 0.14, None),  # 15
        (25.263, 7.66, 1.618),
        (127.432, 0.08, None),
        (22.961, 8.38, 1.48749),
        (-75.531, 2.86, 1.816),
        (19.243, 1.92, None),  # 20
        (40.71, 4.46, 1.72825),
        (-61.155, 0.1, None),
        (-57.625, 11.29, 1.816),
        (-28.277, 2.14, None),
        (-19.412, 1.2, 1.883),  # 25
        (-106.468, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4330181A/example-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
