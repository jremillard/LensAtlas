"""Projection television lens 117.55 mm f/1.07 with three lenses. Optiland 0.7.1.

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
    1: (-0.025983, -1.6706e-07, -1.4185e-11, -8.1843e-15, 1.352e-18),
    2: (1793.1, -5.8324e-08, 1.4525e-11, -5.727e-15, 8.1474e-19),
    5: (0.021057, -7.4476e-07, 3.353e-10, 1.0335e-13, 1.5508e-17),
    6: (-53.698, -1.265e-07, -3.9947e-11, 2.3473e-14, -1.1189e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (98.31, 19.85, 1.491),  # 1
    (21997.6, 83.08, None),
    (113.758, 14.39, 1.589),
    (-245.108, 48.41, None),
    (-55.356, 3.9, 1.491),  # 5
    (830.755, 0.5848002, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4548480A/embodiment-3")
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
