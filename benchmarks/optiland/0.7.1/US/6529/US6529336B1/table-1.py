"""Projection television lens with a diffractive surface, F/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (672.07, 27.225),
    2: (769.94, 26.526),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.2325e-06, -7.5049e-10, -2.713e-13, -4.1105e-16, 4.4689e-19, -1.005e-22),
    2: (0.0, -2.1192e-07, 3.0589e-11, -1.9537e-13, -1.3666e-15, 1.4025e-18, -3.2263e-22),
    9: (0.0, 9.1273e-07, 1.9563e-09, 2.4017e-12, -2.9884e-15, 1.2489e-18, -1.2894e-22),
    10: (0.0, 2.3025e-06, 3.1721e-09, -6.1199e-12, 1.9111e-14, -2.0515e-17, 7.834e-21),
    11: (0.0, -9.3441e-06, 3.6121e-08, -7.8947e-11, 9.0452e-14, -5.1506e-17, 1.0853e-20),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (55.6214, 9.0, 1.4938),  # 1
        (55.9468, 22.11697, None),
        (INF, 0.0, None),
        (63.9494, 18.0, 1.59142),
        (-134.1724, 1.0, None),  # 5
        (19996000.0, 0.005, 9999.0),
        (INF, 6.0, 1.4938),
        (INF, 9.48017, None),
        (-903.7057, 8.0, 1.4938),
        (-96.6566, d10, None),  # 10
        (-40.3999, 4.0, 1.4938),
        (-42.6, 9.0, 1.432),
        (INF, 14.1, 1.562),
        (-350.0, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6529336B1/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
