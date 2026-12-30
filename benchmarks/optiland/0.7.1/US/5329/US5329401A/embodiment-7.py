"""Zoom lens, 13 elements, 18.4 to 27.3 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d6, d11, d14, d23
    1: (17.683, 4.892, 9.792, 44.476112),
    2: (7.495, 8.343, 6.341, 50.869384),
    3: (3.887, 10.354, 4.33, 54.595014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.8928e-06, -6.3815e-09, 8.6133e-12, 9.8912e-17),
}  # fmt: skip


def rows(d6, d11, d14, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (66.171, 2.5, 1.79631),  # 1
        (17.878, 12.0, None),
        (-104.815, 2.0, 1.79668),
        (47.251, 9.44, None),
        (48.413, 3.0, 1.69911),  # 5
        (965.152, d6, None),
        (32.559, 1.5, 1.90265),
        (17.903, 5.0, 1.49782),
        (-46.322, 0.1, None),
        (24.92, 2.0, 1.53172),  # 10
        (38.591, d11, None),
        (-45.932, 2.2, 1.73038),
        (-14.583, 1.5, 1.6968),
        (111.545, d14, None),
        (21.65, 3.0, 1.51454),  # 15
        (65.101, 0.3, None),
        (27.419, 2.0, 1.80458),
        (19.163, 3.0, None),
        (300.132, 3.7, 1.51454),
        (-28.447, 0.1, None),  # 20
        (-472.607, 7.5, 1.59319),
        (-14.54, 1.5, 1.80458),
        (-41.54, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329401A/embodiment-7")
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
