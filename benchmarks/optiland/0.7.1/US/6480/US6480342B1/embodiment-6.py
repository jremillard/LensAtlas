"""Zoom lens, 6 elements, 39.301 to 111.012 mm, f/4.76 to 10.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (12.99, 9.12),
    2: (5.28, 36.5),
    3: (1.64, 72.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (8.736, 7.0798e-05, 3.47056e-07, 7.62762e-09, -1.38761e-10, 2.17801e-12),
    8: (-12.046, -4.38457e-05, -2.55084e-07, -5.8943e-09, 6.57033e-11, -8.03235e-13),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (461.1, 1.45, 1.6935),  # 1
        (55.393, 3.97, None),
        (58.251, 1.7, 1.6727),
        (18.388, 8.44, 1.56384),
        (-14.685, 1.0, None),  # 5
        (INF, d6, None),
        (-98.256, 1.6, 1.58313),
        (43.393, 1.25, None),
        (34.229, 3.71, 1.54814),
        (-43.523, 4.39, None),  # 10
        (-10.66, 1.55, 1.713),
        (-46.608, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-6")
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
