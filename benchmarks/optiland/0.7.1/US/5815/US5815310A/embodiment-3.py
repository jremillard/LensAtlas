"""Mirror and lens system for lithography at 193 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 363.7117  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 2.33031e-10, -2.45108e-16, 1.19279e-20, 7.03022e-26, 0.0, 0.0),
    6: (0.0, -3.13911e-09, 5.791e-12, -7.42414e-16, 1.18359e-18, -2.35686e-22, 0.0),
    9: (0.0, 1.97475e-10, -1.92949e-16, -1.05508e-21, 3.23255e-27, 0.0, 0.0),
    10: (0.0, -1.51028e-11, -2.24413e-18, -3.43794e-23, -1.20284e-28, 0.0, 0.0),
    11: (0.0, 1.19897e-07, 1.63739e-11, 1.80437e-15, -5.45296e-19, 2.19063e-22, -2.90311e-26),
    12: (0.0, 2.26163e-09, 8.71431e-14, 5.66545e-19, 3.51393e-22, -1.62403e-26, 7.29705e-31),
    13: (0.0, 1.19897e-07, 1.63739e-11, 1.80437e-15, -5.45296e-19, 2.19063e-22, -2.90311e-26),
    14: (0.0, -2.73857e-08, 3.40519e-10, -6.15022e-14, -1.29049e-17, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (528.5985, 30.0, 1.560326),  # 1
    (560.6353, 249.7508, None),
    (-488.9712534, -209.7508, "mirror"),
    (-83.4955, -15.0, 1.560326),
    (-75.5672, -11.615, None),  # 5
    (-181.1131577, 11.615, "mirror"),
    (-75.5672, 15.0, 1.560326),
    (-83.4955, 407.8622, None),
    (-1860.845941, -635.1022, "mirror"),
    (980.545968, 707.6022, "mirror"),  # 10
    (257.8788434, -134.7903, "mirror"),
    (174.9934377, 134.7903, "mirror"),
    (257.8788434, 17.5, 1.560326),
    (356.2408045, 10.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815310A/embodiment-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
