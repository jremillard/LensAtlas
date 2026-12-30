"""Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.201613e-08, 3.554666e-13, -3.442541e-16, 8.565884e-20, -1.071073e-23, 5.20712e-28),
    3: (-1.672235, 2.280202e-08, -7.033732e-13, 3.718998e-17, -2.8623e-21, 1.492277e-25, -2.707991e-30),
    4: (-1.049283, 1.235688e-08, -1.490507e-12, 7.744144e-16, -3.61288e-19, 9.419452e-23, -9.922151e-27),
    6: (0.0, 2.918278e-08, 4.292516e-15, 6.272355e-18, -7.663849e-22, 4.479081e-26, -7.629337e-31),
    9: (0.0, 1.320709e-08, -8.609941e-13, 1.501924e-17, -1.136497e-21, 4.453112e-26, -1.452102e-30),
    12: (0.0, 1.980383e-07, 2.532422e-11, 3.138382e-15, 4.147537e-19, 2.365835e-23, 1.782122e-26),
    15: (0.0, -1.871714e-08, -6.639558e-12, 2.88745e-16, -2.996064e-20, 2.959532e-24, -6.2984e-29),
    16: (0.0, -3.265199e-08, -6.424945e-12, -9.334562e-16, 5.226456e-20, 3.674846e-26, 1.155101e-28),
    18: (0.0, -2.362902e-08, -2.527146e-12, 1.65638e-15, 2.693269e-20, -6.493817e-24, -4.440784e-28),
    21: (0.0, 2.563403e-08, -8.361181e-11, -1.336716e-15, 7.803202e-18, 3.786297e-22, -7.589609e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (586.085, 16.642, 1.56),  # 1
    (-710.026, 244.154, None),
    (-293.735, -213.13, "mirror"),
    (634.175, 224.502, "mirror"),
    (692.102, 18.31, 1.56),  # 5
    (-893.803, 0.1, None),
    (223.331, 68.784, 1.56),
    (726.029, 73.396, None),
    (244.65, 29.831, 1.56),
    (754.199, 319.081, None),  # 10
    (213.429, 15.0, 1.56),
    (104.913, 106.241, None),
    (INF, 20.0, None),
    (712.703, 86.305, 1.56),
    (-278.062, 3.439, None),  # 15
    (182.736, 24.81, 1.56),
    (-564.68, 0.782, None),
    (157.087, 23.136, 1.56),
    (1255.657, 1.227, None),
    (87.955, 50.999, 1.56),  # 20
    (123.472, 35.13, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-7")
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
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
