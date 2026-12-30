"""Zoom lens, 16 elements, 8 to 64 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d13, d30
    1: (1.3793, 27.2186, 6.1288, 19.99999),
    2: (19.41, 7.158, 8.159, 19.99985),
    3: (29.351, 3.85, 1.526, 19.99968),
}


def rows(d5, d10, d13, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (68.1165, 1.87, 1.78472),  # 1
        (38.5219, 13.5, 1.62041),
        (25151.3683, 0.15, None),
        (42.6858, 7.5, 1.62041),
        (142.3524, d5, None),  # 5
        (336.5803, 1.0, 1.72916),
        (16.328, 5.5, None),
        (-177.3882, 3.4, 1.80518),
        (-20.6994, 1.0, 1.72916),
        (32.4097, d10, None),  # 10
        (-15.0752, 1.0, 1.58913),
        (57.9535, 2.0, 1.80518),
        (-156.4333, d13, None),
        (-140.9467, 3.2, 1.51112),
        (-23.2467, 0.1, None),  # 15
        (71.2551, 3.2, 1.56873),
        (-54.0741, 5.0, None),
        (INF, 2.0, None),
        (37.4988, 3.7618, 1.48749),
        (-115.2936, 2.45, None),  # 20
        (-22.4039, 1.4443, 1.84666),
        (-62.0749, 3.5, None),
        (154.4449, 2.0593, 1.80518),
        (32.4881, 3.8, None),
        (479.9838, 3.12, 1.48749),  # 25
        (-31.9806, 0.1, None),
        (45.2918, 4.64, 1.48749),
        (-28.3955, 0.15, None),
        (21.7612, 3.5, 1.48749),
        (75.8496, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629293A/embodiment-2")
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
