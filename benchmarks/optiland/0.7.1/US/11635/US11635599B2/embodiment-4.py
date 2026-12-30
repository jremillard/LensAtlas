"""Infrared projection lens, 3 elements, 4.47 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.52977, -0.01254, 0.64475, -0.8268, -5.5242, 27.16, -43.519, 25.245),
    4: (-102.02, 1.0022, -2.1057, -5.0806, 39.904, 63.879, -650.37, 991.55),
    5: (-84.639, -1.801, 2.7348, -1.1584, -595.62, 5231.5, 13012.0, -195670.0),
    6: (-0.73369, -3.6147, 27.387, -41.35, 1024.4, -23871.0, 253280.0, -1163000.0),
    7: (4.1572, 0.041679, -1.5716, -33.595, 437.05, -1964.5, 4310.1, -3800.0),
    8: (-0.67031, -0.14911, -0.11446, -9.4871, 41.914, -39.742, -151.42, 286.99),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.43, None),  # 1
    (INF, -0.43, None),
    (0.903, 0.721, 1.62),
    (2.08, 0.773, None),
    (1.678, 0.213, 1.62),  # 5
    (0.362, 0.564, None),
    (-1.687, 0.539, 1.62),
    (-0.649, 0.5, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11635599B2/embodiment-4")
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
