"""Wide and fast zoom lens for an electronic camera, 7-21 mm, f/2, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.35  # no value depends on it

POSITIONS = {  # d7, d12, d16, d18, d21, d28
    1: (37.57075, 2.1, 13.40047, 3.0, 2.4, -8.02852e-05),
    2: (9.72435, 7.59133, 7.90914, 3.05679, 7.83454, -0.0001220608),
    3: (2.0, 13.50047, 2.0, 2.94574, 13.85472, -0.0001830635),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 1.0781e-05, 1.627e-08, 0.0),
    11: (0.0, -5.8866e-05, -1.5919e-07, 1.9936e-09),
    18: (0.0, -1.7356e-06, 1.3962e-07, -1.7316e-09),
}  # fmt: skip


def rows(d7, d12, d16, d18, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (91.7296, 7.5, 1.6968),  # 1
        (287.8496, 0.2, None),
        (47.8618, 1.5, 1.7725),
        (16.3969, 11.0, None),
        (-75.9174, 1.5, 1.56384),  # 5
        (16.5686, 6.0, 1.84666),
        (28.6535, d7, None),
        (-34.1397, 0.9, 1.7552),
        (47.2127, 4.0, 1.57099),
        (-69.1396, 0.2, None),  # 10
        (18.4227, 3.5, 1.58913),
        (-29.3472, d12, None),
        (INF, 2.7647, None),
        (-23.9786, 2.5, 1.801),
        (-12.2274, 1.0, 1.51823),  # 15
        (24.7381, d16, None),
        (125.9661, 2.5, 1.6968),
        (-45.3982, d18, None),
        (22.9888, 6.0, 1.58913),
        (-15.7476, 1.2, 1.80518),  # 20
        (-47.3187, d21, None),
        (INF, 17.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.6, 1.54771),
        (INF, 1.0, None),  # 25
        (INF, 0.75, 1.52249),
        (INF, 0.8638, None),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6967782B2/example-1")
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
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
