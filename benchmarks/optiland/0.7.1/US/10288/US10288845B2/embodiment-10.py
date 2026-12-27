"""US10288845B2/embodiment-10: camera lens, 5 elements, 12.02 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 12.02 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.201, 2.779, (1.545, 56)),  # 1
    (-11.286, -0.094, None),
    (INF, 0.406, None),  # 3: stop
    (-5.181, 0.546, (1.639, 23.3)),
    (5.746, 0.127, None),  # 5
    (3.714, 0.355, (1.544, 56)),
    (3.704, 0.856, None),
    (11.584, 0.35, (1.544, 56)),
    (4.045, 0.05, None),
    (3.28, 0.518, (1.66, 20.4)),  # 10
    (7.88, 0.501, None),
    (INF, 0.625, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.925, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.1813, -2.3867e-03, 2.0484e-03, -1.414e-03, 4.9329e-04, -9.9942e-05, 1.055e-05, -4.7026e-07),
    2: (15.392, 3.1567e-02, -3.1388e-02, 1.8302e-02, -7.1343e-03, 1.6891e-03, -2.1334e-04, 1.0766e-05),
    4: (-35.754, 1.0538e-01, -1.4999e-01, 1.3466e-01, -7.5189e-02, 2.4822e-02, -4.3855e-03, 3.1758e-04),
    5: (12.164, 2.2118e-01, -3.4195e-01, 1.9975e-01, 1.0446e-01, -2.0247e-01, 9.7864e-02, -1.6066e-02),
    6: (3.8422, 1.3176e-01, -2.9368e-01, 1.2595e-01, 2.1841e-01, -2.9513e-01, 1.3432e-01, -2.1632e-02),
    7: (4.7569, 6.3969e-03, -6.9677e-02, 1.6208e-02, 1.0956e-01, -1.3726e-01, 6.5935e-02, -1.1542e-02),
    8: (50.69, 6.0327e-03, -2.2023e-02, 1.5812e-02, -1.7281e-02, 1.333e-02, -4.3317e-03, 4.8393e-04),
    9: (-99.0, 1.1967e-01, -2.1124e-01, 3.1214e-01, -3.1057e-01, 1.7498e-01, -5.0071e-02, 5.6626e-03),
    10: (-10.695, -8.8665e-03, -6.7117e-03, 7.3613e-02, -1.049e-01, 6.4105e-02, -1.8042e-02, 1.8883e-03),
    11: (11.094, -2.308e-02, -8.1652e-03, 2.5926e-02, -2.2684e-02, 9.5249e-03, -1.7772e-03, 8.6478e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288845B2/embodiment-10")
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
