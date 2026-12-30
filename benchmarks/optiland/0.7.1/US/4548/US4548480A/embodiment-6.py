"""Projection television lens 96.92 mm f/0.89 with three lenses and a curved tube face. Optiland 0.7.1.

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
    1: (0.0, -2.76622e-07, -1.52745e-11, -1.90966e-14, -1.06965e-19),
    2: (0.0, 9.12985e-08, -1.04358e-11, -1.53427e-14, 2.94458e-18),
    5: (0.0, -6.41927e-06, 3.34918e-09, -5.65787e-13, 1.6524e-17),
    6: (0.0, -2.36123e-06, 4.83295e-10, 1.30169e-13, -4.39349e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.266, 24.0, 1.491),  # 1
    (8041.5, 56.21, None),
    (107.784, 17.19, 1.589),
    (-162.452, 38.46, None),
    (-66.324, 4.0, 1.491),  # 5
    (192.269, 7.02, None),
    (INF, 11.3, 1.507),
    (-2350.0, -12.06582, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4548480A/embodiment-6")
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
