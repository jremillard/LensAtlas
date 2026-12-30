"""Retrofocus wide-angle lens, 9 elements, 1 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d9, d16
    1: (INF, 0.56265, 0.125, 1.93777),
    2: (39.3527, 0.54335, 0.11535, 1.96683),
    3: (9.3881, 0.48458, 0.08597, 2.058319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8388, -0.09644, 0.045947, -0.081773, 0.066672),
}  # fmt: skip


def rows(d4, d9, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (27.6121, 0.1062, 1.840421),  # 1
        (0.7047, 0.9374, None),
        (3.0865, 0.2188, 1.860741),
        (-12.0267, d4, None),
        (2.7473, 0.2188, 1.4645),  # 5
        (-1.9382, 0.0063, None),
        (1.1586, 0.3438, 1.4645),
        (-0.9912, 0.125, 1.796681),
        (2.5041, d9, None),
        (INF, 0.0938, None),  # 10
        (-3.9371, 0.3125, 1.796681),
        (1.3819, 0.25, 1.5168),
        (-0.9759, 0.0063, None),
        (3.0386, 0.0625, 1.80384),
        (0.9629, 0.3375, 1.48749),  # 15
        (-1.5346, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805349A/embodiment-5")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
