"""Miniature camera lens, 5 elements, 3.98 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.05939, -0.0032894, -0.0057245, 0.00029888, 0.0, 0.0),
    3: (0.0, -0.015994, -0.0075062, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.030586, -0.0027023, 0.0039594, -0.0022081, 0.0, 0.0),
    5: (0.0, -0.080308, -0.015157, 0.0071354, -0.0074399, 0.0, 0.0),
    6: (0.0, 0.0019525, -0.014559, 0.011328, -0.0045401, 0.0, 0.0),
    7: (0.0, -0.012034, -0.012424, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.042205, 0.0069982, -0.044999, 0.028235, -0.009073, 0.0),
    9: (-5.5298, -0.035237, 0.05777, -0.02613, 0.0062679, -0.00066199, 0.0),
    10: (0.0, -0.093297, 0.028431, -0.0035119, 0.00012193, -4.0383e-07, 0.0),
    11: (-5.378, -0.065603, 0.027662, -0.0085024, 0.0016226, -0.00016506, 6.5402e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-2500.0, 0.736, 1.544),
    (-2.513, 0.04, None),
    (2.81, 0.4, 1.651),
    (1.544, 0.187, None),  # 5
    (2.446, 0.801, 1.544),
    (5.089, 0.645, None),
    (-4.282, 0.757, 1.544),
    (-0.966, 0.059, None),
    (4.007, 0.5, 1.544),  # 10
    (0.822, 0.426, None),
    (INF, 0.3, 1.517),
    (INF, 0.84, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304288B2/table-13")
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
