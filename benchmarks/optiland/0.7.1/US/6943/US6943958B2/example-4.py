"""Zoom lens, 12 elements, 11.08 to 21.17 mm, f/2.85 to 3.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.55  # no value depends on it

POSITIONS = {  # d12, d23, d26
    1: (28.71626, 31.30349, -0.000258),
    2: (10.80422, 40.12841, -0.000307),
    3: (1.26559, 49.1045, -0.000325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.9686, 1.3528e-05, -2.1707e-08, 1.0537e-10, -1.4357e-12),
    19: (-2.5267, 1.022e-05, 5.0542e-08, -4.7099e-10, 0.0),
    20: (-1.1009, 2.8262e-05, 2.5189e-08, -4.7553e-10, 0.0),
}  # fmt: skip


def rows(d12, d23, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (40.0655, 2.7, 1.7725),  # 1
        (17.5863, 6.612, None),
        (25.7506, 2.9, 1.8061),
        (12.0877, 10.3938, None),
        (76.6337, 1.6, 1.8044),  # 5
        (35.3282, 2.1363, None),
        (33.4764, 4.7115, 1.72825),
        (-185.2077, 4.55446, None),
        (-89.4707, 1.5, 1.883),
        (75.9172, 0.291, None),  # 10
        (52.6242, 3.0, 1.76182),
        (441.0221, d12, None),
        (INF, 1.0, None),
        (32.9566, 3.4867, 1.56732),
        (-63.1956, 5.5488, None),  # 15
        (509.8453, 3.9566, 1.497),
        (-18.2618, 1.7488, 1.804),
        (56.1153, 0.1174, None),
        (23.7029, 8.1876, 1.58313),
        (-25.8538, 0.1076, None),  # 20
        (-53.7863, 2.9145, 1.8061),
        (20.0996, 8.9527, 1.497),
        (-19.0753, d23, None),
        (INF, 4.65, 1.51633),
        (INF, 1.0, None),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943958B2/example-4")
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
