"""US11460678B2/embodiment-4: wide-angle lens, 7 elements, 1.95 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.95 / 2.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.145, 0.516, (1.545, 56.1)),  # 1
    (1.962, 0.729, None),
    (2.993, 0.971, (1.639, 23.5)),
    (4.39, 0.223, None),
    (INF, -0.066, None),  # 5: stop
    (2.225, 0.527, (1.545, 55.5)),
    (-5.604, -0.019, None),
    (INF, 0.159, None),
    (4.11, 0.596, (1.544, 56)),
    (-2.864, 0.158, None),  # 10
    (-0.874, 0.365, (1.639, 23.5)),
    (-2.512, -0.065, None),
    (INF, 0.118, None),
    (1.347, 0.891, (1.544, 56)),
    (9.859, 0.35, None),  # 15
    (1.802, 0.48, (1.587, 28.3)),
    (1.298, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.328, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 8.9708e-02, -4.7586e-02, 1.6787e-02, -3.8492e-03, 5.4132e-04, -4.2072e-05, 1.3916e-06, 0.0, 0.0),
    2: (0.027423, 1.9875e-01, -9.0282e-02, 1.1257e-01, -2.2288e-01, 2.4312e-01, -1.1948e-01, 2.083e-02, 0.0, 0.0),
    3: (-30.145, 1.1369e-01, -1.7707e-01, 1.8632e-01, -1.0646e-01, 2.0041e-02, 2.9243e-04, 0.0, 0.0, 0.0),
    4: (-54.598, 1.3744e-02, 3.1843e-01, -1.5993e+00, 5.2969e+00, -8.4169e+00, 5.2529e+00, 0.0, 0.0, 0.0),
    6: (-2.7691, -7.3865e-02, 2.0635e-03, 9.3668e-01, -3.7612e+00, 6.2206e+00, -3.7539e+00, 0.0, 0.0, 0.0),
    7: (-6.0864, -4.2699e-01, 4.8164e-01, -5.9136e-01, 1.0741e+00, -1.9664e+00, 1.7273e+00, -2.8792e-01, 0.0, 0.0),
    9: (-13.913, -4.2784e-01, 7.4118e-01, -2.995e+00, 9.6278e+00, -1.6436e+01, 1.347e+01, -4.0869e+00, 0.0, 0.0),
    10: (-3.1431, 4.2362e-02, -9.2109e-01, 8.6064e-01, 1.271e+00, -3.8377e+00, 3.1003e+00, -7.3322e-01, 0.0, 0.0),
    11: (-1.1822, 9.5247e-01, -4.0582e+00, 1.3806e+01, -4.047e+01, 9.0554e+01, -1.383e+02, 1.3044e+02, -6.7309e+01, 1.4453e+01),
    12: (-30.241, -8.4085e-03, -5.0257e-01, 1.9506e+00, -3.4276e+00, 3.6465e+00, -2.5786e+00, 1.2261e+00, -3.5651e-01, 4.704e-02),
    14: (-0.62108, -4.4367e-01, 4.7595e-01, -4.2236e-01, 2.7652e-01, -1.2957e-01, 3.9723e-02, -7.0662e-03, 5.9411e-04, -1.43e-05),
    15: (0.0, -7.7558e-02, -2.0115e-02, 4.7058e-02, -7.2969e-03, -1.1572e-02, 6.8025e-03, -1.6157e-03, 1.812e-04, -7.8266e-06),
    16: (-0.60923, -3.5735e-01, 8.8999e-02, 2.328e-02, -2.655e-02, 1.2944e-02, -4.5323e-03, 1.0053e-03, -1.1822e-04, 5.5117e-06),
    17: (-0.9399, -3.6884e-01, 2.3337e-01, -1.1179e-01, 3.8561e-02, -9.4067e-03, 1.5758e-03, -1.7273e-04, 1.1196e-05, -3.2591e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
