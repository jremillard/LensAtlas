"""Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (15.08, 7.339551),
    2: (7.081, 30.121674),
    3: (2.279, 67.910435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00011066, -1.4425e-07, 1.8504e-09, -1.9215e-10),
    2: (0.0, 0.00022289, -2.1013e-07, 3.0607e-08, -1.1483e-09),
    3: (0.0, 1.7319e-05, 8.4165e-07, -3.2329e-08, -9.003e-10),
    4: (0.0, 1.1314e-05, 1.9783e-06, -7.5349e-08, 1.9872e-10),
    9: (0.0, 4.4904e-05, 2.4274e-07, 1.3836e-09, -4.4066e-15),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (35.0, 2.0, 1.49241),  # 1
        (35.0, 2.3, None),
        (35.0, 2.0, 1.49241),
        (35.0, 1.5, None),
        (567.45, 2.5, 1.834),  # 5
        (19.768, 9.2, 1.62041),
        (-14.566, 1.0, None),
        (INF, d8, None),
        (-46.164, 3.0, 1.6727),
        (-27.37, 4.9, None),  # 10
        (-11.284, 1.8, 1.741),
        (-50.102, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666233A/example-4")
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
