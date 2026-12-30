"""Zoom lens, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d26
    1: (0.5, 31.38, 1.88, 8.0, 4.430331),
    2: (18.18, 13.7, 5.35, 4.53, 4.454247),
    3: (29.93, 1.95, 1.55, 8.33, 4.507503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-4.797077, 2.349963e-05, -9.871715e-07, 2.685512e-09, -2.003012e-11),
}  # fmt: skip


def rows(d5, d10, d16, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (54.278, 1.0, 1.84666),  # 1
        (29.854, 4.45, 1.62299),
        (-797.426, 0.1, None),
        (30.864, 3.05, 1.62299),
        (104.568, d5, None),  # 5
        (34.965, 0.62, 1.72),
        (8.71, 2.63, None),
        (-11.489, 0.6, 1.72),
        (7.146, 2.54, 1.78471),
        (35.974, d10, None),  # 10
        (INF, 1.4, None),
        (16.897, 3.75, 1.497),
        (-11.908, 0.85, 1.78471),
        (-19.448, 0.1, None),
        (16.81285, 2.75, 1.58913),  # 15
        (-36.295, d16, None),
        (-46.557, 0.6, 1.62041),
        (12.451, d18, None),
        (29.01, 1.7, 1.6485),
        (-18.719, 0.1, None),  # 20
        (34.902, 0.55, 1.8061),
        (6.715, 0.26, None),
        (7.923, 2.15, 1.5924),
        (-30.544, 1.0, None),
        (INF, 3.69, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760966A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
