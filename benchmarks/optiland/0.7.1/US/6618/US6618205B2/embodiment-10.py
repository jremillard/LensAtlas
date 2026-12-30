"""Endoscope objective with two focal lengths for a close look, 1.33 to 1.88 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.066  # no value depends on it

POSITIONS = {  # object distance, d4, d10, d13
    1: (10.0, 1.03, 1.6, 0.05),
    2: (2.5, 0.4, 3.46, 0.05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.024204, -0.011663, 0.0071918),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (1.091, 0.34, None),
        (1.751, 0.57, 1.84666),
        (2.192, d4, None),
        (INF, 0.06, None),  # 5
        (13.767, 1.33, 1.883),
        (-1.917, 0.57, None),
        (20.953, 0.45, 1.84666),
        (1.609, 1.15, 1.58913),
        (-2.573, d10, None),  # 10
        (INF, 1.0, 1.51633),
        (INF, 0.3, 1.53113),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618205B2/embodiment-10")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
