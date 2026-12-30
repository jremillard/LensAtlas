"""Camera lens, 7 elements, 4.069 mm, f/1.599. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.91305, -0.00018232, -2.8001e-05, 6.1391e-06, 4.9933e-07, -3.1914e-07, 4.8583e-08, -3.6304e-09, 1.3739e-10, -2.1064e-12),
    4: (6.6681, 0.00062602, 4.4327e-05, -6.2094e-06, 7.8802e-07, 1.9008e-08, -1.3652e-08, 1.4315e-09, -6.5412e-11, 1.1702e-12),
    13: (-24.107, -0.00013326, -0.0007049, 0.00026658, -7.6403e-05, 1.341e-05, -1.4522e-06, 9.24e-08, -3.1391e-09, 4.3907e-11),
    14: (0.0, 0.0016206, -0.0010695, 0.000237, -3.5316e-05, 3.3865e-06, -2.085e-07, 7.9751e-09, -1.722e-10, 1.6016e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.318, 0.8, 1.6511),  # 1
    (4.396, 5.334, None),
    (-7.296, 4.457, 1.7504),
    (-11.995, 0.05, None),
    (7.404, 2.752, 1.744),  # 5
    (-84.809, 1.105, None),
    (9.784, 0.859, 1.4378),
    (-30.568, 0.05, None),
    (8.913, 1.772, 1.6204),
    (-4.703, 0.0, None),  # 10
    (-4.703, 0.5, 1.7552),
    (7.532, 1.044, None),
    (11.264, 5.467, 1.5267),
    (-83.294, 0.5, None),
    (INF, 0.4, 1.5233),  # 15
    (INF, 0.4, None),
    (INF, 0.3, 1.5168),
    (INF, 0.166, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12366731B2/embodiment-2")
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
