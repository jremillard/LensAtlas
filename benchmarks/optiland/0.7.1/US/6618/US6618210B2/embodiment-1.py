"""Zoom lens, 9 elements, 4.39 to 13.28 mm, f/2.6 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d8, d16, d18
    1: (INF, 14.86375, 3.86743, 1.5),
    2: (INF, 6.83898, 4.28784, 5.77836),
    3: (INF, 1.4, 3.41189, 14.68381),
    4: (100.0, 14.86375, 3.58234, 1.78509),
    5: (100.0, 6.83898, 3.71649, 6.3497),
    6: (100.0, 1.4, 1.5, 16.5957),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 0.00076443, 3.152e-05, -6.3998e-07),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (22.3939, 1.8, 1.80518),  # 1
        (348.5738, 0.1, None),
        (15.7649, 1.0, 1.8061),
        (4.0548, 2.8, None),
        (-11.4208, 0.8, 1.58913),  # 5
        (21.0401, 0.1309, None),
        (8.5617, 1.8749, 1.80518),
        (19.837, d8, None),
        (INF, 1.0, None),
        (9.2527, 1.9, 1.58913),  # 10
        (-20.2043, 0.1, None),
        (6.8812, 3.1, 1.51633),
        (-8.7661, 1.0, 1.801),
        (7.3857, 0.9, None),
        (132.9473, 1.6, 1.58913),  # 15
        (-62.6369, d16, None),
        (12.4195, 2.0, 1.48749),
        (-20.1996, d18, None),
        (INF, 1.9, 1.54771),
        (INF, 0.8, None),  # 20
        (INF, 0.75, 1.51633),
        (INF, 1.15, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-1")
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
