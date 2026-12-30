"""Small fisheye lens, 5 elements, 0.68 mm, f/3.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.034  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0267, 0.008705, -4.528e-05, -2.289e-06),
    4: (-0.3662, 0.009131, -0.00061, 0.0008233),
    6: (-0.4033, -0.001157, -0.004853, -0.007421),
    7: (0.5682, 0.02767, -0.01325, -0.0192),
    10: (-0.4523, 0.03225, -3.031, 17.24),
    11: (-1.7323, 0.09519, 0.2786, 0.05991),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.273, 0.6, 1.5251),  # 1
    (4.427, 2.047, None),
    (-12.964, 0.617, 1.5251),
    (3.758, 0.425, None),
    (-6.87, 0.7, 1.5251),  # 5
    (1.481, 0.394, None),
    (1.568, 2.0, 1.6073),
    (2.791, 0.259, None),
    (INF, 0.05, None),
    (0.954, 1.976, 1.5251),  # 10
    (-0.892, 0.498, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-8")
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
