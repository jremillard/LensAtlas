"""Document scanner lens, 6 elements, 31 mm, f/4.5, 0.22 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 171.24  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (-2.0, -0.0001153, 1.933e-05, -7.928e-06, 4.234e-07, 6.59e-08, 4.748e-09, -5.739e-10, -1.235e-11),
    10: (-2.0, -0.0002636, 2.886e-06, -2.47e-06, -6.847e-07, 3.602e-09, 8.835e-09, 1.134e-09, -1.151e-10),
    11: (-0.0022, -0.001365, -0.000108, 1.966e-05, -2.589e-06, 1.949e-09, 1.202e-08, 6.484e-10, -7.41e-11),
    12: (-2.0, -0.001298, -5.434e-05, 3.257e-06, 1.566e-07, -1.558e-09, -3.149e-10, -9.408e-12, 6.107e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.48, 1.46, 1.7552),  # 1
    (11.61, 2.08, None),
    (17.34, 6.27, 1.83481),
    (-121.71, 1.09, 1.6668),
    (31.3, 3.44, None),  # 5
    (INF, 2.85, None),
    (50.69, 7.49, 1.618),
    (-26.64, 1.6, None),
    (-27.78, 4.58, 1.53112),
    (-13.76, 7.89, None),  # 10
    (-20.0, 3.55, 1.58364),
    (38.89, 15.8507, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995291B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
