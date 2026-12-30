"""Projection television lens 140.02 mm f/1.01 with three lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.15934, -1.1823e-07, 9.199e-12, -3.3846e-15, 2.6734e-19),
    5: (-6.33e-05, -1.6693e-11, 2.8769e-14, 4.6312e-18, 4e-18),
    6: (2452.0, 1.8603e-06, -1.0821e-09, 2.6821e-13, -2.6e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.505, 22.83, 1.491),  # 1
    (-768.89, 103.4, None),
    (149.949, 23.06, 1.589),
    (-224.496, 60.42, None),
    (-68.655, 6.9, 1.491),  # 5
    (-3379.868, -2.421896, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4548480A/embodiment-1")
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
