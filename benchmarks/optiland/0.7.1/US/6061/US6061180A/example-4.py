"""Zoom lens, 16 elements, 28.89 to 131.18 mm, f/4 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d17, d20, d23, d29
    1: (2.0, 17.5, 1.0, 1.5, 11.5, 38.355791),
    2: (13.23, 11.67, 6.08, 3.78, 6.13, 45.731326),
    3: (33.51, 2.54, 4.45, 7.04, 2.51, 52.819488),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 8.12554e-06, 2.37589e-08, -4.61167e-11, 3.27083e-13),
}  # fmt: skip


def rows(d5, d13, d17, d20, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (86.13, 2.0, 1.84666),  # 1
        (47.978, 8.7, 1.62299),
        (224.073, 0.2, None),
        (45.524, 7.0, 1.713),
        (133.141, d5, None),  # 5
        (76.162, 1.2, 1.834),
        (13.607, 5.9, None),
        (-59.519, 1.1, 1.804),
        (46.879, 0.2, None),
        (23.797, 4.5, 1.84666),  # 10
        (-48.376, 0.5, None),
        (-35.278, 1.0, 1.7725),
        (64.416, d13, None),
        (INF, 0.5, None),
        (26.714, 1.0, 1.84666),  # 15
        (15.581, 4.2, 1.60311),
        (-46.708, d17, None),
        (28.636, 3.6, 1.51742),
        (-26.013, 1.0, 1.83481),
        (-375.586, d20, None),  # 20
        (-48.925, 3.1, 1.84666),
        (-15.457, 1.0, 1.72342),
        (56.51, d23, None),
        (124.26, 4.3, 1.58313),
        (-35.522, 0.2, None),  # 25
        (43.139, 8.0, 1.51742),
        (-26.719, 2.4, None),
        (-25.599, 1.4, 1.80518),
        (224.92, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061180A/example-4")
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
