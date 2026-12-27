"""US8649115B2/embodiment-1: wide-angle lens, 5 elements, 2.83 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.83 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.008, None),  # 1: stop
    (3.548, 0.568, (1.544, 55.9)),
    (-3.152, 0.154, None),
    (-34.168, 0.24, (1.64, 23.3)),
    (-100.0, 0.199, None),  # 5
    (-1.779, 0.24, (1.64, 23.3)),
    (-5.062, 0.184, None),
    (-1.756, 0.604, (1.544, 55.9)),
    (-0.642, 0.05, None),
    (1.16, 0.35, (1.544, 55.9)),  # 10
    (0.532, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.607, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-21.364, -3.4793e-02, -2.2251e-01, 7.7268e-02, -4.8894e-01, 3.3207e-02, -7.8812e-02),
    3: (-1.0, -3.6692e-01, -1.0894e-01, 2.9003e-01, -2.5628e-01, -2.8744e-01, 1.4813e-01),
    4: (-1.0, -3.3558e-01, -5.6043e-01, 6.955e-01, -6.5552e-01, 9.6871e-01, -3.2518e-01),
    5: (-1.0, -1.9653e-02, -5.9161e-01, 4.5847e-01, -3.6256e-01, 1.5349e-01, 0.0),
    6: (-8.3936, -9.028e-02, -7.092e-02, -1.1506e-01, 3.8508e-01, -1.8048e-01, 1.8598e-01),
    7: (-1.3911, 4.2634e-02, -1.0897e-01, 1.4787e-01, -5.429e-03, -5.3279e-02, 2.3716e-02),
    8: (0.94292, 1.5118e-01, 1.3017e-01, -2.5371e-01, 2.5531e-01, -1.2488e-01, -4.571e-03),
    9: (-3.2841, -2.8096e-01, 2.7367e-01, -1.4356e-01, 6.1737e-02, 5.8887e-03, -1.7252e-05),
    10: (-4.6737, -6.9165e-02, 1.7111e-02, -3.6355e-03, 1.1181e-04, 1.4122e-04, 1.5383e-05),
    11: (-3.7985, -7.5496e-02, 2.8606e-02, -9.8847e-03, 2.1546e-03, -2.7442e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649115B2/embodiment-1")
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
