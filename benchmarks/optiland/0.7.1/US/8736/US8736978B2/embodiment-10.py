"""Miniature camera lens, 5 elements, 3.67 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.40468, -0.027068, 0.062377, -0.1989, 0.27472, -0.17191, -0.028832),
    3: (-1.0, -0.11952, 0.32896, -0.45378, 0.071794, 0.21453, -0.16955),
    4: (-49.702, -0.30175, 0.93511, -1.4583, 1.0298, -0.33298, 0.040319),
    5: (-3.7352, -0.28232, 0.83812, -1.0903, 0.67605, -0.16823, 0.016355),
    6: (-38.491, -0.097542, 0.058127, -0.091393, 0.15705, -0.18998, 0.073006),
    7: (-1.0, -0.12552, 0.10985, -0.29022, 0.35344, -0.25672, 0.07065),
    8: (-1.0665, -0.11784, 0.13087, -0.14567, 0.10782, -0.06348, 0.012316),
    9: (-3.1447, -0.12714, 0.081474, -0.030397, 0.013963, -0.00051897, -0.00080506),
    10: (-88.362, -0.070998, 0.0054265, 0.0035183, -0.00015988, -9.2967e-05, 6.0446e-06),
    11: (-7.7358, -0.08915, 0.034976, -0.012145, 0.0027162, -0.00034575, 1.8442e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.16, None),  # 1
    (1.705, 0.456, 1.544),
    (14.129, 0.143, None),
    (6.571, 0.25, 1.64),
    (2.082, 0.25, None),  # 5
    (3.372, 0.453, 1.544),
    (24.498, 0.506, None),
    (-2.81, 0.694, 1.544),
    (-0.794, 0.23, None),
    (-5.637, 0.328, 1.544),  # 10
    (1.059, 0.5, None),
    (INF, 0.21, 1.517),
    (INF, 0.594, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8736978B2/embodiment-10")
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
