"""US8488259B2/embodiment-8: miniature camera lens, 5 elements, 4.28 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.28 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.6906, 0.521, (1.544, 55.9)),  # 1
    (13.5416, 0.044, None),
    (INF, 0.061, None),  # 3: stop
    (3.3355, 0.268, (1.634, 23.8)),
    (1.81987, 0.201, None),  # 5
    (INF, 0.293, None),
    (-17.4326, 0.414, (1.544, 55.9)),
    (-6.6454, -0.172, None),
    (INF, 0.73, None),
    (-3.4815, 0.773, (1.544, 55.9)),  # 10
    (-0.76394, -0.843, None),
    (INF, 1.015, None),
    (-2.23208, 0.351, (1.544, 55.9)),
    (1.2911, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.782, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.01969, -2.77284e-02, 1.42037e-02, -4.8246e-02, 3.90653e-02, -4.83806e-03, -8.34533e-04),
    2: (-7.43546, -6.77401e-02, 2.05987e-01, -3.16543e-01, 3.90403e-01, -2.19081e-01, 5.63344e-02),
    4: (11.961, -2.12772e-01, 3.29725e-01, -5.37759e-01, 6.67581e-01, -6.24181e-01, 2.11322e-01),
    5: (2.61889, -1.70066e-01, 1.69138e-01, -2.34664e-01, 2.1311e-01, -2.20657e-01, 5.88417e-02),
    7: (253.078, -8.71528e-02, 1.61808e-02, -1.22079e-02, 2.07558e-02, -1.96562e-02, 2.08425e-02),
    8: (0.819022, -9.77433e-02, 3.18097e-02, -4.72988e-02, 1.97705e-02, -4.50365e-03, 2.94169e-03),
    10: (-20.666, -1.95459e-01, 1.12176e-01, -5.58088e-02, 5.44538e-03, 9.41714e-05, -5.36539e-04),
    11: (-3.56868, -1.35173e-01, 7.9306e-02, -2.53671e-02, 3.41726e-03, 1.69566e-04, -2.44271e-05),
    13: (-28.3365, -1.71159e-02, -3.26247e-03, 2.17227e-03, -1.81901e-04, -1.3408e-05, 1.70785e-06),
    14: (-11.3432, -4.47457e-02, 7.30888e-03, -1.27973e-03, 9.77894e-05, 4.5853e-07, -2.07833e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8488259B2/embodiment-8")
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
