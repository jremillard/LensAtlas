"""Magnifying endoscope objective, 11 elements, up to 3.13 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.062  # no value depends on it

POSITIONS = {  # object distance, d11, d14, d16
    1: (500.0, 0.08, 0.12, 5.04),
    2: (3.74, 0.08, 4.96, 0.2),
    3: (0.01, 4.92, 0.12, 0.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.176972, 0.175754, -1.55218, 0.827607),
}  # fmt: skip


def rows(d11, d14, d16):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (3.7989, 0.33, 1.88814),  # 1
        (0.726, 0.568, None),
        (INF, 0.5, 1.51564),
        (INF, 0.337, None),
        (-36.0718, 1.06, 1.48915),  # 5
        (-1.1626, 0.269, 1.85504),
        (-1.4134, 0.016, None),
        (4.6694, 0.955, 1.48915),
        (-1.3002, 0.2, 2.01169),
        (-2.0147, 0.16, None),  # 10
        (INF, d11, None),
        (-164.6544, 0.16, 1.6052),
        (1.2497, 0.648, 1.59667),
        (4.3451, d14, None),
        (6.7639, 0.2, 1.56606),  # 15
        (3.8773, d16, None),
        (6.5091, 0.852, 1.49846),
        (-5.4683, 0.04, None),
        (2.9449, 1.34, 1.48915),
        (-4.5431, 0.11, None),  # 20
        (-3.8082, 0.327, 1.93429),
        (9.8379, 0.425, None),
        (INF, 0.311, 1.52498),
        (INF, 0.147, None),
        (INF, 1.0, 1.51825),  # 25
        (INF, 0.0, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7511892B2/example-5")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
