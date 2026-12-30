"""Wide-angle projection lens for a mirror chip, 11.2578 mm, F/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.068171, 3.704251e-07, -1.773038e-09, 2.586699e-12, -1.350369e-15),
    2: (-1.080023, -3.950647e-07, -1.071853e-08, 1.462552e-11, -1.035022e-14),
    12: (-6729.726862, -4.546386e-05, -1.908974e-07, 2.662512e-09, -2.171104e-11),
    20: (1.349085, 6.028083e-06, 5.573375e-09, 1.681841e-11, 5.542812e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (55.203, 5.0, 1.490901),  # 1
    (23.856, 7.977, None),
    (51.569, 2.0, 1.62041),
    (20.953, 14.07, None),
    (-33.488, 2.0, 1.744),  # 5
    (31.698, 4.65, None),
    (242.91, 5.5, 1.84666),
    (-56.232, 0.52, None),
    (32.267, 7.9, 1.65412),
    (-135.746, 24.87, None),  # 10
    (INF, 7.5, None),
    (-1072.605, 0.1, 1.5202),
    (5513.648, 4.69, 1.497),
    (-12.467, 0.5, None),
    (-12.562, 2.0, 1.7552),  # 15
    (24.265, 7.07, 1.497),
    (-24.809, 0.5, None),
    (-75.256, 5.66, 1.497),
    (-22.694, 0.1, 1.5202),
    (-25.996, 0.5, None),  # 20
    (370.391, 6.07, 1.84666),
    (-36.397, 5.0, None),
    (INF, 27.0, 1.5168),
    (INF, 4.5, None),
    (INF, 2.75, 1.472),  # 25
    (INF, 1.55, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6560041B2/table-4")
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
