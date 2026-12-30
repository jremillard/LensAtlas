"""Eyepiece for an electronic viewfinder, 2 elements, 21.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7
    1: (15.018, 3.07),
    2: (15.452, 2.636),
    3: (15.978, 2.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.000247882, 9.35287e-06, -1.90201e-07, 1.96341e-09),
    7: (0.0, -1.14659e-06, 3.23812e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 1.5, 1.5231),  # 1
        (INF, 1.35, None),
        (INF, d3, None),
        (-9.6061, 1.7, 1.6355),
        (-26.9385, 0.3, None),  # 5
        (20.7423, 1.5011, 1.5316),
        (-9.8387, d7, None),
        (INF, 0.8, 1.49171),
        (INF, 16.0, None),
        (INF, 0.0, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12055703B2/example-3")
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
