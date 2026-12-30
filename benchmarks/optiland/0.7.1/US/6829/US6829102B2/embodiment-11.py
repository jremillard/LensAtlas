"""Zoom lens, 9 elements, 5.93 to 16.86 mm, f/2.8 to 4.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (20.29, 4.07, 4.205, 1.000353),
    2: (8.28, 9.24, 4.046, 0.999713),
    3: (1.52, 18.25, 3.131, 1.000117),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000232229, -6.31837e-06, 4.27101e-07, -2.21703e-08, 4.75981e-10, -6.35199e-13, -1.3656e-13, 1.51878e-15),
    8: (0.0, -0.000116901, -3.08214e-08, -6.84811e-08, 1.84472e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -4.24072e-05, 5.78346e-06, -2.30527e-07, 3.88547e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (27.153, 1.5, 1.7725),  # 1
        (8.488, 2.33, None),
        (29.611, 1.2, 1.7433),
        (8.616, 2.74, None),
        (15.215, 2.37, 1.71736),  # 5
        (274.175, d6, None),
        (INF, 1.0, None),
        (9.107, 1.77, 1.8042),
        (57.756, 1.4, None),
        (10.88, 0.88, 1.82027),  # 10
        (5.494, 2.41, 1.48749),
        (16.048, 0.8, 1.84666),
        (7.345, 0.59, None),
        (29.391, 1.6, 1.7725),
        (-27.788, d15, None),  # 15
        (17.406, 1.88, 1.58913),
        (111.481, d17, None),
        (INF, 1.98, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829102B2/embodiment-11")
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
