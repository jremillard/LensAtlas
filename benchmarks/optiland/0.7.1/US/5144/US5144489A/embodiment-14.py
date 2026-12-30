"""Zoom lens, 10 elements, 29.8 to 78.502 mm, f/4.1 to 10.8. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (11.9272, 3.505529),
    2: (5.1605, 22.215972),
    3: (1.5363, 48.615506),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -5.098e-06, 1.095e-07, -6.103e-10, 8.906e-13),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (18.312, 2.3, 1.7335),  # 1
        (28.459, 2.5, None),
        (-24.299, 1.6, 1.80411),
        (88.659, 2.0, None),
        (747.848, 1.1, 1.78797),  # 5
        (11.874, 4.1, 1.51823),
        (-24.512, 0.2, None),
        (18.381, 4.0, 1.51823),
        (-10.738, 1.1, 1.79631),
        (-16.243, 2.66, None),  # 10
        (INF, 1.2, 1.6228),
        (-81.587, d12, None),
        (-21.409, 3.3, 1.78797),
        (-12.944, 2.5, None),
        (-10.998, 1.2, 1.79668),  # 15
        (-29.477, 2.9, None),
        (-15.95, 1.3, 1.62041),
        (-60.131, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-14")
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
