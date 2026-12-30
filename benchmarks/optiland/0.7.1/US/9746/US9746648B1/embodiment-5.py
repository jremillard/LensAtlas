"""Infrared lens, 4 elements, 1.235 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-18.043, 0.66669, -0.62719, -0.50887, 0.91321, -0.66663, -0.92318),
    3: (-56.553, 1.7321, -4.1744, 18.928, -71.236, 85.793, -13.735),
    5: (20.226, 1.0525, -6.4427, 19.822, -105.35, 462.7, -1164.7),
    6: (-1.4223, 0.10442, -2.474, 9.8575, -1.7606, -96.635, 143.83),
    7: (-0.54258, 1.9915, -1.3391, -24.476, 235.34, -710.22, 791.08),
    8: (-1.937, -1.2388, 9.2976, -48.885, 144.1, -215.73, 132.98),
    9: (-6.4064, -0.45053, 6.7284, -40.043, 112.77, -164.05, 94.888),
    10: (-4.8447, -1.3636, 9.3323, -38.227, 86.191, -104.87, 53.155),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.4, None),  # 1
    (-2.034, 0.267, 1.5264),
    (-2.15, 0.16, None),
    (INF, -0.051, None),
    (2.329, 0.564, 1.5264),  # 5
    (-1.18, 0.281, None),
    (-0.441, 0.34, 1.6149),
    (-0.515, 0.031, None),
    (0.671, 0.278, 1.5264),
    (0.693, 0.539, None),  # 10
    (INF, 0.3, 1.51),
    (INF, 0.045, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746648B1/embodiment-5")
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
