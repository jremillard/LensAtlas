"""Zoom lens for a video camera, 8 elements, 8 to 48 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d7, d9, d16
    1: (2.995, 4.729, 32.896, 20.8672),
    2: (20.373, 14.159, 6.087, 20.8685),
    3: (30.568, 4.611, 5.44, 20.8687),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00027679, -1.8251e-07, -3.3198e-08),
    16: (0.0, 0.00024571, 1.3684e-06, -1.2825e-10),
}  # fmt: skip


def rows(d5, d7, d9, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (117.2922, 2.0, 1.80518),  # 1
        (39.5555, 8.4705, 1.60311),
        (-195.7503, 0.1298, None),
        (33.861, 4.3713, 1.70154),
        (100.0882, d5, None),  # 5
        (-24.3064, 0.999, 1.60311),
        (9.0958, d7, None),
        (-35.0131, 1.5, 1.84666),
        (-24.6748, d9, None),
        (INF, 3.1766, None),  # 10
        (22.4068, 4.0113, 1.7495),
        (159.7938, 9.3162, None),
        (-11.7175, 0.705, 1.84666),
        (-86.7995, 0.5702, None),
        (19.5096, 3.9003, 1.60311),  # 15
        (-9.852, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4995707A/embodiment-2")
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
