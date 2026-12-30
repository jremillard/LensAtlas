"""Eyepiece for an electronic viewfinder, 4 elements, 18.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d3, d11
    1: (1.233, 5.115),
    2: (1.581, 4.767),
    3: (2.273, 4.075),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.145977, 0.000272146, -1.73561e-06, 2.19236e-08, 0.0),
    6: (-1.09467, 2.56093e-05, -4.44964e-06, 5.0927e-08, -4.41561e-10),
    7: (-0.463251, 3.88818e-05, -1.72257e-07, 3.11891e-10, 0.0),
    9: (-2.08074, -8.72954e-05, 2.69143e-07, -1.93777e-09, 4.4226e-12),
    11: (-9.75863, -7.63496e-05, 1.44143e-07, 6.49972e-10, -3.70039e-12),
}  # fmt: skip


def rows(d3, d11):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 1.2, 1.521),  # 1
        (INF, 4.0, None),
        (INF, d3, None),
        (53.3049, 5.06, 1.5348),
        (-12.5161, 2.83, None),  # 5
        (-8.6235, 1.9, 1.651),
        (-70.5875, 0.3, None),
        (311.0313, 7.0, 1.76802),
        (-14.8901, 0.3, None),
        (-53.539, 2.7, 1.5348),  # 10
        (-20.9022, d11, None),
        (INF, 0.8, 1.49171),
        (INF, 23.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-10")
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
