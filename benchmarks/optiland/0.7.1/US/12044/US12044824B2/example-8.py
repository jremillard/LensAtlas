"""Miniature camera lens, 4 elements, 7.61 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.4216, -0.0049592, -0.0022853, -0.00033316, 2.1578e-05, -1.2996e-05, 0.0, 0.0),
    2: (602.6, -0.020597, -0.0011068, -0.0011442, 0.00086726, 0.00010308, 0.0, 0.0),
    4: (137.53, 0.0068602, 0.00094815, -0.0042875, 0.00087833, 0.0, 0.0, 0.0),
    5: (-112.73, 0.022762, 0.016598, 0.0027453, -0.00066723, -0.00061132, 1.2011e-06, 0.0),
    6: (-12.094, -0.044891, 0.0077084, 0.0022965, -0.0003365, -0.00050041, -0.00020815, -5.7838e-05),
    7: (-5.4493, -0.046837, 0.0062303, -0.0052626, 0.0013274, -0.00028733, -1.9688e-05, -8.257e-07),
    8: (-188.33, -0.00038483, 0.006092, -0.0033898, 0.00078709, -8.7256e-05, 8.7897e-06, -6.5551e-06),
    9: (966.59, 0.0016191, 0.0030625, 0.0004673, 5.3937e-05, 1.7622e-07, -1.081e-05, 4.9233e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.742, 1.903, 1.54),  # 1
    (-32.035, 0.262, None),
    (INF, 0.085, None),
    (15.931, 1.803, 1.66),
    (5.561, 0.226, None),  # 5
    (2.2, 0.999, 1.54),
    (1.835, 0.172, None),
    (12.075, 0.999, 1.66),
    (-85.549, 1.662, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 1.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12044824B2/example-8")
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
