"""Zoom lens, 8 elements, 4.41 to 13.34 mm, f/2.8 to 4.4. Optiland 0.7.1.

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
    1: (INF, 16.33165, 6.24388, 0.43365),
    2: (INF, 5.27225, 1.44528, 10.54547),
    3: (INF, 2.40113, 2.657, 17.284),
    4: (100.0, 16.33165, 5.8025, 0.87502),
    5: (100.0, 5.27225, 0.5895, 11.40125),
    6: (100.0, 2.40113, 0.90003, 19.04098),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0010697, 5.2702e-06, 2.0826e-06),
    15: (0.0, -3.9381e-06, 1.4383e-06, -1.8644e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (11.2304, 2.2545, 1.7725),  # 1
        (4.2365, 3.6607, None),
        (40.7014, 0.6681, 1.58313),
        (6.2588, 1.8543, None),
        (9.1628, 1.2803, 1.84666),  # 5
        (15.0798, d6, None),
        (INF, 0.0, None),
        (38.1499, 0.8998, 1.6516),
        (-13.1152, 0.4846, None),
        (6.2796, 1.5325, 1.741),  # 10
        (26.1871, 0.8772, None),
        (-25.9894, 3.0191, 1.7847),
        (5.219, 1.3095, None),
        (-13.0487, 1.2076, 1.6935),
        (-6.7316, d15, None),  # 15
        (8.55, 1.2992, 1.51633),
        (22.6042, d17, None),
        (INF, 0.8, 1.51633),
        (INF, 1.36, 1.54771),
        (INF, 0.8, None),  # 20
        (INF, 0.75, 1.51633),
        (INF, 1.2, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-5")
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
