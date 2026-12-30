"""Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (43.079, 43.618447),
    2: (17.213, 52.270657),
    3: (0.103, 63.039657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -5.8793e-06, -3.6783e-09, -3.2798e-12, -2.0737e-16),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (58.9267, 1.957, 1.72916),  # 1
        (27.2093, 9.691, None),
        (-195.5763, 1.595, 1.64),
        (59.6287, 3.827, None),
        (47.8307, 4.646, 1.834),  # 5
        (190.9372, d6, None),
        (54.411, 2.2, 1.49216),
        (267.1341, 0.1, None),
        (31.9972, 4.503, 1.617),
        (-192.6994, 3.763, None),  # 10
        (40.0207, 4.334, 1.7432),
        (-66.5344, 1.003, 1.7495),
        (54.6416, 1.442, None),
        (166.6187, 1.022, 1.7847),
        (20.7878, 5.174, None),  # 15
        (-158.8882, 4.851, 1.68893),
        (-35.7676, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4711533A/embodiment-3")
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
