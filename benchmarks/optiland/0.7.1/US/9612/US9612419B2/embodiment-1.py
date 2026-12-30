"""Camera lens, 6 elements, 14.3 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.924, 0.000362, 2.199e-06, 8.653e-08, -1.538e-09, -1.146e-11),
    7: (0.0, -2.705e-05, -5.93e-08, -1.315e-07, 4.077e-09, 0.0),
    12: (0.0, -7.183e-05, 4.125e-07, -4.786e-09, 4.825e-11, -3.611e-13),
    13: (-0.244, 7.724e-05, 1.766e-07, 4.445e-09, -2.416e-11, 3.417e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.314, 1.191, 1.55),  # 1
    (5.695, 1.401, None),
    (9.946, 1.568, 1.83),
    (15.921, 2.593, None),
    (INF, 2.311, None),  # 5
    (-7.341, 0.99, 1.91),
    (-11.703, 0.292, None),
    (-60.048, 3.892, 1.95),
    (-11.539, 3.208, None),
    (-8.661, 0.797, 1.71),  # 10
    (-13.517, 0.299, None),
    (-186.849, 5.652, 1.55),
    (-9.395, 19.77, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9612419B2/embodiment-1")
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
