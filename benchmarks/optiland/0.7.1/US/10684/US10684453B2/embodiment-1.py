"""Infrared projection lens, 5 elements, 1.54 mm, f/2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 3
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-0.656, 0.0, 0.0, -0.021, 0.0, 2.36, 0.0, -28.0, 0.0, 172.0, 0.0, -591.0, 0.0, 734.0),
    2: (-7.26, 0.0, 0.0, -0.126, 0.0, -7.1, 0.0, 129.0, 0.0, -1640.0, 0.0, 9520.0, 0.0, -20200.0),
    4: (-2.48, 0.0, 0.0, -1.43, 0.0, -6.91, 0.0, 56.3, 0.0, -210.0, 0.0, 0.0, 0.0, 0.0),
    5: (-11.2, 0.0, 0.0, -6.63, 0.0, 57.0, 0.0, -358.0, 0.0, 1320.0, 0.0, -2660.0, 0.0, 2610.0),
    6: (-1.85, 0.0, 0.0, -3.82, 0.0, 6.16, 0.0, 68.1, 0.0, -436.0, 0.0, 925.0, 0.0, -650.0),
    7: (-1.01, 0.0, 0.0, 0.267, 0.0, -1.11, 0.0, -1.82, 0.0, 22.7, 0.0, -37.0, 0.0, 17.1),
    8: (1.33, -0.448, -0.359, 0.304, 0.0941, 0.0916, -0.00365, 0.00638, -0.0169, -0.0419, -0.0154, -0.00122, 0.00425, 0.0184),
    9: (34.3, 0.0, 0.0, -0.699, 0.0, 1.31, 0.0, -2.44, 0.0, 2.64, 0.0, -1.51, 0.0, 0.364),
    10: (80.0, -0.0138, 0.0482, 0.317, -0.00475, -0.413, -0.00113, 0.18, -0.00043, -0.0237, -5.52e-05, -0.00171, 2.17e-05, 0.000421),
    11: (-3.06, -1.39, 1.33, -0.506, -0.0854, 0.122, 0.00284, -0.0851, 0.000941, 0.039, 0.00285, -0.00905, 0.000184, 0.000399),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.996, 0.314, 1.6337),  # 1
    (2.921, 0.063, None),
    (INF, 0.143, None),
    (-0.968, 0.347, 1.6337),
    (-0.549, 0.288, None),  # 5
    (-0.369, 0.455, 1.6337),
    (-0.341, 0.03, None),
    (-10.798, 0.408, 1.6337),
    (-7.949, 0.03, None),
    (26.806, 0.5, 1.6337),  # 10
    (0.332, 0.331, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10684453B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
