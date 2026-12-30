"""US6791629B2: projection television lens for the blue tube, 76.802 mm, F/1.23, table 8B. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.48  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (876.74, 20.02, 0.00024545),
    2: (968.09, 19.58, 0.00079645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.5805e-06, -1.5334e-09, -1.8486e-12, 2.2341e-15, -8.0476e-19, 9.1471e-23),
    2: (0.0, -6.0069e-07, -2.7534e-09, 1.1799e-13, 9.9301e-16, -3.2345e-19, 1.0905e-23),
    8: (0.0, -3.9273e-06, 1.7096e-09, -5.6384e-12, 3.6138e-15, -2.0924e-18, 5.6175e-22),
    9: (0.0, -1.8177e-06, -1.9054e-09, 2.0396e-12, -4.0608e-15, 3.0507e-18, -1.0959e-21),
    10: (0.0, -1.6986e-06, 1.4046e-08, -3.5551e-11, 4.7576e-14, -3.1232e-17, 8.245e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (52.1461, 5.0, 1.49827),  # 1
        (53.8801, 23.1977, None),
        (INF, -2.0, None),
        (64.0, 30.0, 1.64722),
        (-64.0, 7.0, 1.78402),  # 5
        (-116.2797, 5.22161, None),
        (INF, 12.0, None),
        (-264.3354, 7.3, 1.49827),
        (-92.7348, d9, None),
        (-35.37, 4.0, 1.49827),  # 10
        (-40.0, 9.0, 1.44192),
        (INF, 14.1, 1.56878),
        (-350.0, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791629B2/table-8b")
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
