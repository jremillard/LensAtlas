"""Eyepiece for an electronic viewfinder, 4 elements, 19.04 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.95  # no value depends on it

POSITIONS = {  # d3, d11
    1: (2.627, 1.849),
    2: (2.989, 1.487),
    3: (3.718, 0.758),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.145977, 0.000272146, -1.73561e-06, 2.19236e-08, 0.0),
    6: (-1.09467, 2.56093e-05, -4.44964e-06, 5.0927e-08, -4.41561e-10),
    7: (-0.463251, 3.88818e-05, -1.72257e-07, 3.11891e-10, 0.0),
    9: (-2.08074, -8.72954e-05, 2.69143e-07, -1.93777e-09, 4.4226e-12),
    11: (-2281760.0, -1.19689e-05, -4.67141e-07, 5.52036e-09, -1.99171e-11),
}  # fmt: skip


def rows(d3, d11):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 1.2, 1.521),  # 1
        (INF, 4.0, None),
        (INF, d3, None),
        (176.4372, 5.06, 1.5348),
        (-9.6425, 2.83, None),  # 5
        (-6.8394, 1.9, 1.651),
        (-25.541, 0.3, None),
        (-73.8443, 6.6, 1.76802),
        (-12.0165, 0.3, None),
        (117.3179, 1.5, 1.5348),  # 10
        (-1701.0019, d11, None),
        (INF, 0.8, 1.49171),
        (INF, 23.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-9")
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
