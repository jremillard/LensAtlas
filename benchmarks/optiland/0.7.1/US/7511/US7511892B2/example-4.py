"""Magnifying endoscope objective, 11 elements, up to 2.9 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.067  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d17
    1: (24.0, 2.04, 0.1, 2.88),
    2: (0.97, 3.01, 0.97, 1.04),
    3: (0.02, 0.08, 4.61, 0.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 0.0013312, 0.00230926, -0.00121392, 0.000268075),
}  # fmt: skip


def rows(d8, d14, d17):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (INF, 0.26, 1.88814),  # 1
        (1.0783, 0.84, None),
        (INF, 0.4, 1.51564),
        (INF, 0.3, None),
        (-12.9582, 0.378, 1.59143),  # 5
        (-3.339, 0.244, None),
        (-2.4574, 0.752, 1.59911),
        (-1.8586, d8, None),
        (2.7326, 0.16, 1.88815),
        (1.4033, 0.04, None),  # 10
        (1.3935, 0.628, 1.48915),
        (-1.1556, 0.172, 2.01169),
        (-1.595, 0.072, None),
        (INF, d14, None),
        (-17.0817, 0.2, 1.48915),  # 15
        (1.2784, 0.372, 1.69417),
        (1.7155, d17, None),
        (6.0465, 0.625, 1.49846),
        (-6.142, 0.014, None),
        (4.3161, 0.858, 1.49846),  # 20
        (-5.0355, 0.04, None),
        (12.2602, 0.3, 1.93429),
        (4.4444, 1.932, None),
        (INF, 0.6, 1.52498),
        (INF, 0.18, None),  # 25
        (INF, 1.0, 1.51825),
        (INF, 0.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7511892B2/example-4")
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
out["m_1"] = magnification(lens)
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
