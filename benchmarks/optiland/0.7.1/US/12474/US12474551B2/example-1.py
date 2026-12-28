"""US12474551B2/example-1: camera lens, 11 elements, 29.109 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 29.109 / 2.9
HALF_FIELD = 25.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (259.44525, 1.0, (1.58254, 59.44)),  # 1
    (11.42635, 2.89, None),
    (95.17947, 1.13, (1.51633, 64.14)),
    (18.50036, 1.0, None),
    (18.74098, 3.75, (1.80611, 33.29)),  # 5
    (-72.28533, 2.0, None),
    (INF, 6.69, None),  # 7: stop
    (79.8183, 3.71, (1.497, 81.54)),
    (-18.45388, 1.87, None),
    (-11.37137, 1.0, (1.77047, 29.74)),  # 10
    (29.9463, 4.71, (1.497, 81.54)),
    (-17.25886, 0.53, None),
    (40.08092, 5.01, (1.6935, 53.2)),
    (-16.06849, 2.301, None),
    (1355.62916, 2.0, (1.98613, 16.48)),  # 15
    (-58.35203, 0.5, None),
    (-80.63177, 1.71, (1.6727, 32.17)),
    (-31.0144, 0.85, (1.883, 39.22)),
    (17.59974, 13.21, None),
    (-362.90949, 4.47, (1.51633, 64.06)),  # 20
    (-29.00029, 17.731, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.094, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 1.4396948e-05, 0.0, -7.5963315e-07, 0.0, -2.2725354e-09, 0.0, 7.2019214e-10, 0.0, -2.1291689e-11, 0.0, 2.8269476e-13, 0.0, -1.4725889e-15, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -4.0187236e-05, 0.0, -3.8178518e-07, 0.0, -5.4098636e-08, 0.0, 2.3495932e-09, 0.0, -4.916319e-11, 0.0, 4.9032401e-13, 0.0, -1.7126359e-15, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.7843847e-05, 0.0, -6.5995223e-08, 0.0, 1.8437096e-09, 0.0, -2.5347955e-11, 0.0, 1.5476592e-13, 0.0, 1.1527442e-16, 0.0, -4.4874977e-18, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 3.8791719e-05, 0.0, -1.4891402e-07, 0.0, 3.5802063e-09, 0.0, -4.1769287e-11, 0.0, 2.0464846e-13, 0.0, 6.0430443e-16, 0.0, -7.4079572e-18, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, -2.2626567e-06, -7.0952262e-07, 1.4860493e-07, -4.3810692e-09, -5.4028261e-10, 6.3776223e-12, 1.4554305e-12, 3.5058198e-13, 9.7555868e-15, -1.7508595e-15, -1.4774613e-17, -1.5738626e-17, -9.6280788e-19, 4.3535877e-20, 1.1041635e-20, 2.3670175e-21, -2.0340105e-22),
    21: (0.0, -1.4960212e-05, 5.0389048e-06, -4.8304387e-07, -8.0620131e-10, 1.4080434e-09, 7.9810471e-11, 1.3654881e-12, -5.2410713e-13, -3.7873139e-14, -2.0502988e-15, 5.2818284e-17, 1.5352864e-17, 1.3005284e-18, 5.0895333e-20, -1.5766933e-21, -2.8173143e-23, -4.2744026e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12474551B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
