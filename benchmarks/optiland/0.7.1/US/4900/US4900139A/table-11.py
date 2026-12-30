"""Projection television lens with a thin correction lens, 6 lenses, f = 111.6 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.964e-07, -4.344e-10, -1.037e-13, 1.695e-17, 1.831e-20, 2.021e-24),
    2: (0.0, -3.034e-07, -3.497e-10, -3.718e-14, -1.261e-17, 2.801e-20, -1.241e-24),
    7: (0.0, 6.027e-07, -1.651e-11, 5.166e-15, -6.497e-18, 6.405e-22, -7.613e-25),
    8: (0.0, 1.13e-07, 3.713e-13, -1.677e-14, -8.127e-19, 6.405e-22, -9.106e-25),
    11: (0.0, -3.187e-06, 2.489e-10, -2.606e-13, 1.321e-16, 7.036e-20, -4.831e-23),
    12: (0.0, -8.632e-07, 1.616e-10, -1.755e-14, 2.955e-18, 1.63e-22, -1.388e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (166.333, 9.0, 1.491),  # 1
    (-14321.009, 20.1, None),
    (-600.536, 6.0, 1.785),
    (132.672, 0.08, None),
    (134.262, 15.35, 1.589),  # 5
    (-132.733, 0.2, None),
    (171.218, 7.0, 1.491),
    (100.514, 1.2, None),
    (111.209, 19.45, 1.589),
    (-142.661, 55.75, None),  # 10
    (-68.468, 4.0, 1.491),
    (269.671, 18.73483, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-11")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
