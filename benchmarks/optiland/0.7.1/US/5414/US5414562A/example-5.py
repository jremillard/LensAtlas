"""Zoom lens, 13 elements, 6 to 57.16 mm, f/2.07 to 2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d15, d20, d24
    1: (0.6, 19.7, 4.54, 7.29, 2.004989),
    2: (10.62, 9.68, 1.87, 9.97, 1.998781),
    3: (17.3, 3.0, 8.92, 2.92, 2.04742),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.80726, 6.8053e-05, -4.4829e-06, 2.9613e-07, -5.9723e-09),
    16: (0.68287, -5.9243e-05, 9.6652e-07, -2.0376e-08, 2.2482e-10),
    22: (-2.6364, 5.6735e-05, 7.7705e-07, -6.4496e-08, -8.7562e-10),
}  # fmt: skip


def rows(d5, d11, d15, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (30.961, 0.8, 1.84666),  # 1
        (18.63, 4.55, 1.6968),
        (177.308, 0.15, None),
        (23.129, 2.55, 1.6968),
        (58.099, d5, None),  # 5
        (40.907, 0.6, 1.7725),
        (7.096, 2.5, None),
        (-12.922, 0.6, 1.7725),
        (12.922, 1.1, None),
        (15.628, 1.55, 1.84666),  # 10
        (-202.676, d11, None),
        (16.132, 1.85, 1.58913),
        (-194.719, 1.05, None),
        (-13.986, 1.4, 1.492),
        (-13.759, d15, None),  # 15
        (19.52, 1.4, 1.492),
        (17.435, 0.3, None),
        (19.464, 0.7, 1.84666),
        (8.215, 4.05, 1.6968),
        (-25.843, d20, None),  # 20
        (-19.998, 1.4, 1.492),
        (-15.527, 1.5, None),
        (INF, 4.9, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5414562A/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
