"""US11156803B2/embodiment-9: miniature camera lens, 6 elements, 3.47 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.47 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.305, None),  # 1: stop
    (1.254, 0.474, (1.545, 56.1)),
    (4.065, 0.048, None),
    (5.509, 0.226, (1.669, 19.4)),
    (2.782, 0.19, None),  # 5
    (INF, 0.055, None),
    (6.226, 0.293, (1.544, 56)),
    (9.048, 0.186, None),
    (-94.779, 0.266, (1.566, 37.4)),
    (23.372, 0.288, None),  # 10
    (2.59, 0.426, (1.544, 56)),
    (-12.615, 0.567, None),
    (-2.49, 0.391, (1.534, 55.9)),
    (2.634, 0.101, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.40467, -4.0169e-02, 8.0524e-02, -3.0338e-01, 2.8208e-01, 6.1479e-02, -2.9815e-01, 0.0, 0.0, 0.0),
    3: (-9.1208, -2.6147e-01, 4.2838e-01, -5.4346e-02, -3.8593e-01, 1.1707e-01, 0.0, 0.0, 0.0, 0.0),
    4: (-99.0, -2.4303e-01, 5.985e-01, 1.5328e-01, -1.6015e+00, 1.9932e+00, -8.7205e-01, 0.0, 0.0, 0.0),
    5: (-10.16, -5.355e-02, 5.536e-01, -4.0867e-01, -1.5659e-01, 7.0124e-01, 0.0, 0.0, 0.0, 0.0),
    7: (35.467, -2.5341e-01, 3.9503e-01, -2.2811e+00, 6.5663e+00, -1.0411e+01, 6.7743e+00, 0.0, 0.0, 0.0),
    8: (62.071, -2.2596e-01, 2.9454e-01, -1.5254e+00, 4.3267e+00, -9.6677e+00, 1.4182e+01, -1.2065e+01, 4.6636e+00, 0.0),
    9: (99.0, -3.6566e-01, 9.3439e-01, -2.6984e+00, 5.9132e+00, -9.1264e+00, 8.6113e+00, -4.3136e+00, 8.704e-01, 0.0),
    10: (-95.657, -4.3806e-01, 5.0954e-01, -3.3793e-02, -1.2894e+00, 2.6992e+00, -2.6247e+00, 1.3607e+00, -3.6448e-01, 3.9771e-02),
    11: (-20.575, -7.0881e-02, -1.5313e-01, 2.7863e-01, -2.6002e-01, 5.7883e-02, 6.7139e-02, -4.9032e-02, 1.2365e-02, -1.1159e-03),
    12: (19.758, 3.5849e-02, -2.2452e-01, 3.9083e-01, -4.0318e-01, 2.4649e-01, -8.9347e-02, 1.8783e-02, -2.1018e-03, 9.5942e-05),
    13: (-2.1497, -3.5583e-01, 3.8092e-01, -2.2994e-01, 9.9757e-02, -3.0742e-02, 6.3727e-03, -8.3301e-04, 6.1688e-05, -1.9695e-06),
    14: (-33.287, -2.0533e-01, 1.7595e-01, -9.8054e-02, 3.4677e-02, -7.8067e-03, 1.0725e-03, -8.0974e-05, 2.5531e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
