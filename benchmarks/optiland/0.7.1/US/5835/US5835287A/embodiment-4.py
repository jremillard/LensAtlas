"""Zoom lens, 4 elements, 31.968 to 48.866 mm, f/7.7 to 9.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (20.942, 12.637, 31.31601),
    2: (13.107, 5.693, 38.234191),
    3: (9.391, 0.708, 43.197928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.35909e-05, 7.80273e-06, -5.37476e-07, 1.26136e-08),
    8: (0.0, -0.000105993, 2.31902e-07, -1.16653e-08, 5.8436e-11),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-68.4915, 1.507, 1.618),  # 1
        (37.3001, d2, None),
        (31.3519, 2.512, 1.49108),
        (-112.6607, 1.256, None),
        (INF, d5, None),  # 5
        (13.9286, 5.023, 1.48749),
        (94.9568, 4.735, None),
        (43.4515, 1.633, 1.58518),
        (17.2904, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835287A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
