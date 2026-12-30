"""Microscope built into a smartphone, 7.8x, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it
DISTANCE = 1.35  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.0, -0.0412, 0.00263, 0.000419, 0.00012, -4.67e-05, 3.66e-06, 0.0),
    4: (-11.8, -0.0167, 0.000693, 0.000712, -4.52e-05, -1.63e-05, 2e-06, 0.0),
    5: (-2.89, 0.00975, -0.0208, 0.00482, -0.000119, -0.000503, 6.8e-05, 0.0),
    6: (-1.8, 0.0188, -0.0561, -0.00205, 0.00631, -0.00114, 4.56e-05, 0.0),
    7: (-0.474, 0.0188, 0.0354, -0.0129, -0.0261, 0.0257, 0.0148, -0.0141),
    8: (-1.0, 0.083, 0.138, -0.138, 0.0639, 0.554, -0.603, 0.0),
    13: (-4.25, -0.000456, 4.14e-06, 3.8e-08, -2.35e-10, -2.87e-12, 1.84e-14, -2.59e-16),
    14: (-2.22, -6.56e-05, -1.71e-06, 4.84e-08, -4.89e-10, 5.45e-12, -3.9e-14, 9.9e-17),
    15: (-3.63, -8.8e-05, 4.06e-07, -2.54e-10, -4.53e-12, -2.35e-15, -3.52e-18, 1.18e-19),
    16: (-6.98, -4.67e-05, -2.71e-09, 7.36e-10, -1.29e-12, -1.96e-14, 4.54e-17, 1.73e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.517),  # 1
    (INF, 1.3, None),
    (13.1, 1.35, 1.53),
    (-1.8, 0.133, None),
    (1.02, 0.345, 1.632),  # 5
    (0.508, 0.967, None),
    (1.28, 1.03, 1.522),
    (5.2, 0.1, None),
    (INF, 0.321, None),
    (23.0, 10.7, 1.7433),  # 10
    (-23.0, 3.2, 1.8466),
    (414.0, 4.24, None),
    (-7.59, 5.84, 1.50914),
    (-8.31, 0.64, None),
    (12.9, 4.96, 1.50914),  # 15
    (11.3, 7.2, None),
    (INF, 6.4, 1.5168),
    (INF, 6.38, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12638664B2/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
