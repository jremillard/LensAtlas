"""Camera lens, 7 elements, 19 mm, f/3.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.66498, 0.00029, 0.0, 0.0, 0.0, 0.0),
    6: (-2.29482, 0.00075, -2e-05, 0.0, 0.0, 0.0),
    7: (23.17055, -0.00145, 0.00012, 0.0, 0.0, 0.0),
    8: (0.0599, -0.00327, 2e-05, -1e-05, 0.0, 0.0),
    9: (0.06127, -0.00276, 0.0002, -1e-05, 0.0, 0.0),
    10: (-2.70287, -0.00298, 0.00031, -2e-05, 0.0, 0.0),
    11: (3.07508, -0.00267, -5e-05, 4e-05, -1e-05, 0.0),
    12: (-0.07208, -0.00583, 0.00036, 0.00011, 2e-05, -1e-05),
    13: (-1.03685, -0.00551, 0.00025, 8e-05, 1e-05, 0.0),
    14: (-8.4343, -0.00366, 0.0, 3e-05, 1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 6.3, 1.723),
    (INF, 6.3, 1.723),
    (INF, 9.0, None),
    (4.98, 2.121, 1.534),  # 5
    (-11.61, 0.1, None),
    (-62.32, 1.232, 1.615),
    (4.14, 1.442, None),
    (4.85, 1.109, 1.671),
    (23.1, 0.1, None),  # 10
    (14.73, 0.5, 1.615),
    (3.27, 1.505, None),
    (6.12, 0.899, 1.544),
    (12.25, 8.403, None),
    (INF, 0.21, 1.519),  # 15
    (INF, 0.379, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11796760B2/table-1")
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
