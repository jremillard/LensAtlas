"""Miniature camera lens, 3 elements, 4.999 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (25.8408, -0.0684156, -0.0621334, 0.010721, -0.0907655, 0.0135422, 0.117743, -0.168189),
    3: (1.33811, -0.0270276, -0.0135115, -0.009193, 0.0144867, -0.00170906, -0.00642628, 0.00230094),
    4: (-0.870481, 0.13182, -0.0489328, -0.0459531, 0.171754, -0.190477, 0.0995204, -0.0200904),
    5: (3.47671, 0.017717, 0.0152602, 0.0102408, -0.00672558, -0.000221879, 0.000916894, -0.000173257),
    6: (-8.37097, -0.00617947, 0.000563553, 0.000228399, -6.1881e-05, 5.00436e-06, -9.86419e-08, -1.25937e-08),
    7: (-2.93906, -0.0165471, 0.000209079, -0.000491484, 5.77343e-05, -3.23446e-06, 1.25237e-07, -6.90898e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.35, None),  # 1
    (4.89911, 1.152, 1.60602),
    (-2.08542, 0.6618, None),
    (-0.9582, 1.0272, 1.58387),
    (-4.53286, 0.336, None),  # 5
    (2.24956, 2.2162, 1.53116),
    (6.57816, 0.3, None),
    (INF, 0.43, 1.51633),
    (INF, 0.964632, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7532416B2/example-3")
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
