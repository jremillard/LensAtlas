"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.026887, -1.3132e-06, 2.0819e-09, -2.94016e-11, 2.1963e-14),
    10: (-0.075049, 3.2428e-06, -9.56333e-09, 1.14013e-10, -2.1065e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.763, 6.029, 1.816),  # 1
    (119.022, 2.397, 1.84666),
    (44.056, 0.1, None),
    (16.271, 3.456, 1.84666),
    (10.708, 11.906, None),  # 5
    (-9.425, 2.537, 1.84666),
    (-12.983, 0.1, None),
    (-122.993, 1.429, 1.84666),
    (120.723, 5.378, 1.816),
    (-19.791, 27.96, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.006011626, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-43")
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
