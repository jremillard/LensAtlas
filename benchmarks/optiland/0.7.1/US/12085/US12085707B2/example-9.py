"""Wide-angle lens, 12 elements, 0.801 mm, f/3.555 to 3.603. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.04  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (12.5, 0.294, 1.26851),
    2: (2.1, 1.0808, 0.48171),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.4408, -0.11358, 0.013043, -0.028998),
    8: (0.2651, -0.015431, 0.0068384, 0.0),
    16: (0.0, 0.12142, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.25, 1.883),  # 1
        (0.8666, 0.5899, None),
        (-67.891, 0.4204, 1.62004),
        (-11.648, 0.225, None),
        (-1.9029, 0.25, 1.804),  # 5
        (2.7315, 0.6194, 1.80518),
        (-3.0429, d7, None),
        (1.7618, 0.4866, 1.51633),
        (2.1, d9, None),
        (1.8693, 0.8282, 1.63854),  # 10
        (-1.266, 0.25, 1.801),
        (255.5774, 0.1, None),
        (INF, 0.1, None),
        (1.5979, 0.819, 1.801),
        (0.7863, 0.65, 1.497),  # 15
        (2.2032, 0.2, None),
        (1.4729, 0.85, 1.497),
        (-2.4872, 0.3, 1.816),
        (-9.6848, 0.2, None),
        (INF, 0.4, 1.494),  # 20
        (INF, 0.6, None),
        (3.186, 0.561, 1.76182),
        (INF, 0.3, 1.51633),
        (INF, 0.0259, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12085707B2/example-9")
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
print(json.dumps(out))
