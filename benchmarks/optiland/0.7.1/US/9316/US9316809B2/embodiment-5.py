"""US9316809B2/embodiment-5: miniature camera lens, 4 elements, 2.8 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.8 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.128, None),  # 1: stop
    (1.306, 0.659, (1.544, 55.9)),
    (-10.09, 0.227, None),
    (-1.002, 0.338, (1.634, 23.8)),
    (-0.8, 0.144, None),  # 5
    (-1.32, 0.408, (1.634, 23.8)),
    (INF, 0.206, None),
    (1.104, 0.568, (1.535, 55.7)),
    (1.057, 0.45, None),
    (INF, 0.175, (1.517, 64.2)),  # 10
    (INF, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5129, 2.8558e-02, 3.5112e-02, -7.8922e-01, 1.4215e+00, -5.7288e-01, -3.9443e+00, 3.1711e+00),
    3: (-37.931, -2.4625e-01, -6.2599e-01, 1.4205e+00, -3.9616e+00, 1.0338e+01, -1.3716e+01, 6.1682e+00),
    4: (-2.1436, -6.5474e-02, -5.2105e-01, 4.1057e+00, -8.4082e+00, 1.1251e+01, -1.0601e+01, 4.734e+00),
    5: (-5.9982, 2.735e-01, -6.1322e-01, 2.072e+00, -5.8726e-01, -3.407e+00, 4.9886e+00, -2.0533e+00),
    6: (-23.677, 9.412e-01, -3.4881e+00, 7.9043e+00, -1.2193e+01, 1.104e+01, -4.7636e+00, 3.5024e-01),
    7: (-1.0, 1.2293e-01, -2.8911e-01, 4.0318e-01, -4.1189e-01, 2.5872e-01, -8.7395e-02, 1.1735e-02),
    8: (-9.122, -2.0233e-01, 7.9213e-02, -2.1769e-03, -8.3816e-04, -2.0127e-03, 7.8774e-04, -8.4295e-05),
    9: (-5.9058, -1.4542e-01, 9.6653e-02, -7.1235e-02, 3.8053e-02, -1.3144e-02, 2.5107e-03, -1.9442e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316809B2/embodiment-5")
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
