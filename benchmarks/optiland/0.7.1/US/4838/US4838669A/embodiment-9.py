"""Zoom lens, 7 elements, 35 to 70 mm, f/4.5 to 5.6. Optiland 0.7.1.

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
    1: (11.545, 7.000135),
    2: (5.518, 21.757667),
    3: (1.501, 41.429011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.0085, 3.6829e-05, 9.259e-08, 1.4435e-09, -1.5887e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (22.773, 2.95, 1.717),  # 1
        (65.441, 1.46, None),
        (-21.16, 1.6, 1.834),
        (51.134, 2.72, None),
        (27.701, 4.65, 1.51633),  # 5
        (-28.122, 0.15, None),
        (62.038, 2.66, 1.51633),
        (-25.17, 1.48, None),
        (INF, d9, None),
        (180.006, 2.85, 1.51742),  # 10
        (-19.4, 0.15, None),
        (-38.117, 1.19, 1.72916),
        (68.543, 5.05, None),
        (-12.084, 1.75, 1.72916),
        (-35.726, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-9")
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
