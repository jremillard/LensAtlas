"""Zoom lens, 18 elements, 31.7 to 101.4 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d19, d25, d30, d32
    1: (37.38, 2.346, 3.182, 0.709, 37.798815),
    2: (14.847, 7.769, 7.79, 13.147, 37.803294),
    3: (1.7, 18.8, 3.21, 19.904, 37.832776),
}


def rows(d11, d19, d25, d30, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (-134.508, 0.974, 1.8061),  # 1
        (86.134, 2.075, None),
        (1812.57, 3.438, 1.84666),
        (-82.1858, 2.791, None),
        (-2626.6621, 0.9109, 1.8061),  # 5
        (37.527, 0.1566, None),
        (33.7558, 2.3717, 1.84666),
        (51.2964, 0.9124, None),
        (87.6457, 0.9559, 1.51633),
        (33.6919, 1.5749, 1.64769),  # 10
        (36.0551, d11, None),
        (35.5343, 1.8704, 1.834),
        (21.8849, 6.3337, 1.6968),
        (-72.4562, 0.7333, 1.84666),
        (-619.0383, 0.068, None),  # 15
        (101.811, 2.4937, 1.6583),
        (-112.8304, 0.5208, None),
        (24.464, 2.9234, 1.497),
        (76.6686, d19, None),
        (INF, 1.5908, None),  # 20
        (-62.842, 1.103, 1.51821),
        (194.99, 4.365, None),
        (33.698, 0.65, 1.50378),
        (13.497, 1.887, 1.56883),
        (14.494, d25, None),  # 25
        (-37.67, 1.802, 1.50378),
        (-19.517, 0.0133, None),
        (-27.795, 3.613, 1.51742),
        (-10.676, 0.538, 1.834),
        (-23.183, d30, None),  # 30
        (-24.323, 2.597, 1.7847),
        (-19.7, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5416639A/embodiment-3")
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
