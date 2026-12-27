"""USRE46747E/embodiment-2: miniature camera lens, 5 elements, 2.85 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.183, None),  # 1: stop
    (0.99517, 0.384, (1.544, 55.9)),
    (3.0012, 0.053, None),
    (4.463, 0.23, (1.65, 21.4)),
    (2.41091, 0.219, None),  # 5
    (-5.5779, 0.308, (1.544, 55.9)),
    (-2.00163, 0.148, None),
    (-1.72324, 0.269, (1.65, 21.4)),
    (-1.89103, 0.474, None),
    (1.44143, 0.413, (1.544, 55.9)),  # 10
    (0.74077, 0.4, None),
    (INF, 0.1, (1.516, 64.1)),
    (INF, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0688502, 2.5892e-02, 2.2223e-02, 6.60918e-02, 6.19733e-01, -9.41374e-01, 8.55178e-02, 0.0),
    3: (-30.0, -3.13122e-01, 4.83341e-01, -5.98899e-01, 1.79077e+00, -2.68994e-01, -1.22676e-01, -1.818e+00),
    4: (3.0, -5.79512e-01, 9.15215e-01, -6.28339e-03, -4.3844e-01, 7.57127e-02, 7.84947e-02, 0.0),
    5: (-16.0883, -2.97877e-02, 1.03649e+00, -1.1136e+00, 2.05247e+00, -3.71567e-02, 8.06883e-01, 0.0),
    6: (2.43205, -2.49204e-01, 2.78333e-01, 7.77147e-01, -2.23445e-01, -1.59406e+00, 2.80195e+00, 0.0),
    7: (-2.28263, -7.02749e-02, -2.40392e-01, 6.28421e-01, 4.12552e-01, -5.30755e-01, -1.96983e-02, 0.0),
    8: (-18.8163, 1.08745e-01, -7.85078e-01, 1.16013e+00, -1.10042e+00, 2.36807e-01, 4.2067e-01, -6.20491e-01),
    9: (0.284586, 3.18903e-01, -4.20075e-01, 1.06162e-01, 2.1632e-01, -1.16204e-01, -1.40508e-01, 9.50575e-02),
    10: (-30.0, -2.94009e-01, 1.17479e-01, -5.13621e-02, 1.18668e-02, 4.58634e-03, -8.02211e-04, -2.82421e-04),
    11: (-7.45249, -1.27522e-01, 4.66619e-02, -1.82663e-02, 3.99323e-03, -1.25535e-03, 2.35232e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46747E/embodiment-2")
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
