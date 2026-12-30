"""Zoom lens, 12 elements, 4.8 to 12.8 mm, f/2.58 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d18, d22
    1: (15.275, 1.17, 6.86, 1.072785),
    2: (8.982, 10.323, 4.0, 1.069799),
    3: (2.8, 18.245, 2.259, 1.074961),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (4.492, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0396, -0.0001595, -4.8677e-06, 1.1077e-07, -7.1574e-09, 0.0),
    9: (0.0745, -0.00021338, -2.7376e-06, -1.2249e-07, 0.0, 0.0),
    17: (-13.88, 0.00062509, -4.6408e-05, 3.9484e-06, -1.7953e-07, 0.0),
    18: (-1.99348, -1.3615e-06, -2.0891e-05, 1.5372e-06, 4.9048e-09, -5.3253e-09),
}  # fmt: skip


def rows(d7, d14, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (22.792, 1.0, 1.80432),  # 1
        (6.229, 2.5, None),
        (INF, 7.2, 1.84666),
        (INF, 0.831, None),
        (-24.708, 0.5, 1.5168),  # 5
        (8.329, 2.145, 1.62004),
        (-32.788, d7, None),
        (INF, 0.0, None),
        (6.608, 2.471, 1.68893),
        (5.889, 1.489, 1.7725),  # 10
        (-56.295, 0.5, 1.74077),
        (5.472, 0.711, None),
        (16.423, 1.138, 1.7433),
        (-28.916, d14, None),
        (-8.438, 0.8, 1.6727),  # 15
        (-27.478, 0.1, None),
        (14.047, 1.91, 1.522),
        (-8.669, d18, None),
        (INF, 1.4, 1.64426),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.6168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900947B2/example-6")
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
