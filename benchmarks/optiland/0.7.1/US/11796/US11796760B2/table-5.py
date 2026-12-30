"""Camera lens, 5 elements, 19 mm, f/3.27. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.62152, 0.00029, 2e-05, 0.0, 0.0),
    6: (0.0, 0.00193, 2e-05, -2e-05, 0.0),
    7: (0.0, 0.00094, 0.0001, -3e-05, 0.0),
    8: (0.0, -0.00303, 2e-05, 0.0, 0.0),
    9: (0.0, -0.00022, -1e-05, -2e-05, 0.0),
    10: (0.0, -0.00252, 2e-05, -3e-05, 0.0),
    11: (0.0, -0.00654, -0.0003, 4e-05, 0.0),
    12: (0.0, -0.00401, -0.00023, 0.0001, -1e-05),
    13: (0.0, -0.00697, 0.00029, 6e-05, 0.0),
    14: (0.0, -0.00713, 0.00029, 4e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 5.5, 1.723),
    (INF, 5.5, 1.723),
    (INF, 3.0, None),
    (4.61, 2.218, 1.534),  # 5
    (-10.08, 0.113, None),
    (-9.3, 0.3, 1.615),
    (4.79, 0.89, None),
    (7.54, 1.067, 1.671),
    (74.15, 0.1, None),  # 10
    (5.45, 1.071, 1.615),
    (3.82, 2.815, None),
    (4.62, 0.506, 1.534),
    (4.65, 5.563, None),
    (INF, 0.21, 1.519),  # 15
    (INF, 3.148, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11796760B2/table-5")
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
