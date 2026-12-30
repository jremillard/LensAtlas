"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.06, 8.825812),
    2: (5.249, 24.817538),
    3: (2.04, 48.303847),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.0, 2.9669e-05, 1.1162e-07, -1.6093e-09, 1.5341e-11, 7.173e-14),
    8: (0.0, 5.8053e-05, 2.405e-08, 1.0665e-08, -1.2709e-10, 8.7161e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (20.888, 1.8, 1.5168),  # 1
        (49.855, 1.2, None),
        (-17.949, 1.0, 1.77551),
        (-37.815, 4.675, None),
        (35.945, 3.5, 1.5168),  # 5
        (-16.745, 2.0, None),
        (INF, d7, None),
        (-70.68, 4.0, 1.7552),
        (-102.492, 6.0, None),
        (-9.637, 1.044, 1.7495),  # 10
        (-21.15, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-16")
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
