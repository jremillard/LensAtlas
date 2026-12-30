"""Zoom lens, 8 elements, 4.41 to 13.24 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d17
    1: (INF, 13.30207, 4.11833, 0.56074),
    2: (INF, 3.83944, 1.56989, 6.6868),
    3: (INF, 1.0996, 2.20463, 10.92554),
    4: (100.0, 13.30207, 3.67469, 1.00438),
    5: (100.0, 3.83944, 0.54024, 7.71645),
    6: (100.0, 1.0996, 0.21287, 12.9173),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00073055, 1.4909e-05, 1.3224e-06),
    10: (0.0, -0.00022984, -2.1835e-05, 7.9507e-07),
    15: (0.0, 0.001851, -9.5323e-06, 4.1304e-05),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (14.7934, 2.096, 1.7725),  # 1
        (4.5435, 2.7386, None),
        (13.0787, 0.8405, 1.58313),
        (6.3354, 1.1498, None),
        (7.3765, 1.2782, 1.76182),  # 5
        (11.294, d6, None),
        (INF, 0.0, None),
        (25.9146, 1.1797, 1.6935),
        (756.1108, 0.4844, None),
        (4.5059, 1.712, 1.741),  # 10
        (22.9535, 0.5539, None),
        (46.0232, 1.4469, 1.80518),
        (4.4336, 0.5653, None),
        (10.6033, 0.9423, 1.6935),
        (236.81, d15, None),  # 15
        (7.1938, 1.1173, 1.51633),
        (14.3445, d17, None),
        (INF, 0.8, 1.51633),
        (INF, 1.36, 1.54771),
        (INF, 0.8, None),  # 20
        (INF, 0.75, 1.51633),
        (INF, 1.2, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-6")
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
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
