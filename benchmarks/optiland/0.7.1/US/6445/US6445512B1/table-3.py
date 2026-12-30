"""Projection television lens with better contrast, 76.9-77.3 mm, F/1.2-1.21, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (982.2, 28.031, 0.0),
    2: (862.69, 28.567, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.5279e-06, -2.5091e-10, 3.1049e-13, -5.1932e-17, 3.9878e-22, -3.2253e-25),
    2: (-210.39, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.4488e-07, -2.6319e-10, -8.7145e-13, 4.8158e-16, -3.5438e-20, -6.9851e-24),
    4: (0.0, -2.4369e-06, 4.0362e-10, 1.377e-13, -4.0433e-16, 3.7989e-19, -9.0044e-23),
    7: (0.0, -4.2376e-06, 7.3887e-10, -1.9975e-12, 6.4526e-16, 9.629e-19, -5.5629e-22),
    8: (0.0, -4.0474e-06, -1.6877e-09, 7.4813e-15, 7.4285e-16, 2.3295e-19, -3.2497e-22),
    9: (0.0, 2.2387e-07, -2.4544e-10, 3.8443e-12, -4.9023e-15, 4.3072e-18, -1.639e-21),
    10: (0.0, 9.733e-07, 4.9031e-09, -7.6044e-12, 1.0596e-14, -5.7514e-18, 8.8474e-22),
    11: (0.0, -4.5889e-06, 1.6253e-08, -3.1557e-11, 3.6166e-14, -2.2102e-17, 5.6074e-21),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (183.8607, 10.0, 1.49354),  # 1
        (-334.6885, 8.91596, None),
        (-404.065, 7.0, 1.59495),
        (109.3349, 1.3, None),
        (99.3167, 21.0, 1.64128),  # 5
        (-99.3167, 0.5, None),
        (59.7183, 9.0, 1.49354),
        (77.4899, 12.5581, None),
        (429.278, 9.0, 1.49354),
        (-123.5628, d10, None),  # 10
        (-40.042, 4.0, 1.49354),
        (-45.0, 9.0, 1.432),
        (INF, 14.1, 1.562),
        (-350.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6445512B1/table-3")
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
