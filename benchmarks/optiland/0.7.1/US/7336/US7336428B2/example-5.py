"""Zoom lens, 9 elements, 4.03 to 18.388 mm, f/2.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.2  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (32.78, 4.5, 3.73),
    2: (12.74, 12.56, 2.29),
    3: (2.52, 26.16, 1.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.857, -7.20658e-05, -2.65051e-06, 3.22678e-08, -2.37139e-10),
    9: (-6.35, 7.34191e-05, -1.50741e-09, -7.32193e-08, 2.84738e-09),
    16: (9.919, -0.00155031, 0.000258262, -1.81102e-05, 4.5895e-07),
    17: (3.996, -0.00180199, 0.000374853, -2.56321e-05, 6.32924e-07),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (175.213, 1.72, 1.7725),  # 1
        (10.494, 2.72, None),
        (16.452, 1.45, 1.8061),
        (11.655, 0.2, 1.58913),
        (7.658, 3.06, None),  # 5
        (15.803, 3.15, 1.84666),
        (39.534, d7, None),
        (INF, 0.57, None),
        (18.599, 1.77, 1.7433),
        (-271.497, 0.44, None),  # 10
        (11.608, 3.57, 1.7725),
        (67.817, 2.46, 1.84666),
        (7.841, 0.73, None),
        (34.086, 3.51, 1.48749),
        (-14.106, d15, None),  # 15
        (31.535, 1.44, 1.497),
        (-26.953, d17, None),
        (INF, 0.76, 1.54771),
        (INF, 0.44, None),
        (INF, 0.4, 1.51633),  # 20
        (INF, 0.6, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7336428B2/example-5")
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
