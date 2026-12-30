"""Miniature camera lens, 4 elements, 2.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2105, -0.066921, 0.63813, -9.9791, 85.905, -460.28, 1531.1, -3063.4, 3367.0, -1560.4),
    2: (0.0, -0.23543, 0.94381, -9.5304, 61.172, -251.54, 649.56, -1010.1, 861.08, -308.42),
    3: (-94.7702, -0.66448, 2.3862, -7.9452, 1.6471, 99.158, -393.98, 733.41, -694.39, 268.33),
    4: (4.6208, -0.77751, 3.1039, -11.979, 33.028, -64.516, 92.443, -94.197, 60.727, -18.298),
    5: (-99.0, -0.30809, 0.76278, -2.1661, 5.2389, -8.9415, 5.2523, 7.683, -13.017, 5.3273),
    6: (-1.0642, 0.87775, -3.6403, 13.432, -35.937, 64.72, -75.708, 54.74, -22.07, 3.7753),
    7: (-99.0, -0.45633, 0.78681, -0.92554, 0.57557, -0.050238, -0.1488, 0.089852, -0.021709, 0.0019974),
    8: (-5.6143, -0.26226, 0.34326, -0.34449, 0.23088, -0.10165, 0.028748, -0.004957, 0.00046409, -1.7437e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7085, 0.7213, 1.55),  # 1
    (-163.9002, 0.2936, None),
    (6.8189, 0.2403, 1.67),
    (2.4588, 0.2445, None),
    (-30.854, 0.8105, 1.55),  # 5
    (-0.6427, 0.0324, None),
    (-19.7552, 0.4141, 1.55),
    (0.6737, 0.5177, None),
    (INF, 0.21, 1.52),
    (INF, 0.3457, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768353B2/table-17")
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
