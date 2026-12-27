"""US9977222B2/embodiment-1: miniature camera lens, 6 elements, 4.15 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.297, None),  # 1: stop
    (1.547, 0.639, (1.544, 56)),
    (150.034, 0.054, None),
    (-49.473, 0.23, (1.614, 25.6)),
    (3.218, 0.276, None),  # 5
    (4.401, 0.284, (1.544, 56)),
    (10.653, 0.3, None),
    (-8.774, 0.365, (1.66, 20.4)),
    (-10.55, 0.277, None),
    (3.821, 0.385, (1.614, 25.6)),  # 10
    (2.78, 0.244, None),
    (2.17, 0.73, (1.544, 56)),
    (1.7, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.305, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.46281, 1.0443e-02, -5.9812e-03, 5.1537e-02, -1.6489e-01, 1.9708e-01, -1.0501e-01, 0.0),
    3: (90.0, -2.0332e-01, 6.6843e-01, -1.3088e+00, 1.4768e+00, -9.9013e-01, 2.7787e-01, 0.0),
    4: (90.0, -2.9451e-01, 1.1931e+00, -2.5093e+00, 3.2338e+00, -2.3337e+00, 7.0689e-01, 0.0),
    5: (-1.6161, -1.6467e-01, 6.7837e-01, -1.3303e+00, 1.5945e+00, -8.7008e-01, 1.5302e-01, 0.0),
    6: (-87.911, -2.7214e-02, -2.111e-01, 5.1203e-01, -1.0856e+00, 1.3468e+00, -5.6061e-01, 0.0),
    7: (-62.534, -7.7449e-02, -1.4968e-02, -2.8738e-02, 6.5468e-04, 1.0144e-02, 1.7191e-01, -1.0605e-01),
    8: (-38.134, -2.7045e-02, -5.7465e-02, 1.5178e-01, -2.9625e-01, 2.7883e-01, -9.2313e-02, 0.0),
    9: (-6.6641, 8.4222e-03, -2.4446e-01, 5.1653e-01, -6.2308e-01, 4.4498e-01, -1.6558e-01, 2.4473e-02),
    10: (2.7858, 4.2132e-02, -3.044e-01, 3.5566e-01, -2.7949e-01, 1.2928e-01, -3.1635e-02, 3.243e-03),
    11: (-9.0219, -2.2641e-02, -4.4043e-02, 3.2887e-02, -1.897e-02, 7.4394e-03, -1.5164e-03, 1.1768e-04),
    12: (-10.4, -2.2979e-01, 1.1504e-01, -5.13e-02, 2.1954e-02, -6.0506e-03, 8.6719e-04, -4.9399e-05),
    13: (-0.96167, -2.3964e-01, 1.2184e-01, -5.277e-02, 1.5505e-02, -2.7765e-03, 2.6911e-04, -1.0687e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977222B2/embodiment-1")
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
