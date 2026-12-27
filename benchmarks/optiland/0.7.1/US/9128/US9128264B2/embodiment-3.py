"""US9128264B2/embodiment-3: miniature camera lens, 6 elements, 4.6 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.6 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.175, None),  # 1: stop
    (2.259, 0.727, (1.544, 55.9)),
    (-7.947, 0.102, None),
    (88.912, 0.3, (1.639, 23.5)),
    (4.133, 0.715, None),  # 5
    (-2.883, 0.888, (1.583, 30.2)),
    (-1.82, 0.116, None),
    (-1.782, 0.443, (1.544, 55.9)),
    (-1.334, 0.222, None),
    (2.268, 0.473, (1.633, 23.4)),  # 10
    (1.023, 0.523, None),
    (48.705, 0.492, (1.535, 55.7)),
    (-64.103, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.72192, -5.3635e-03, -2.3169e-02, 1.2546e-02, -1.83e-02, -3.1822e-03, 0.0),
    3: (-52.107, -4.8807e-02, -3.3516e-02, 1.8464e-02, -1.1795e-02, 2.1104e-03, -1.312e-03),
    4: (6.5829, 4.0929e-03, -2.3957e-02, 2.3478e-02, 7.9705e-03, -4.9849e-03, 4.7319e-04),
    5: (-10.265, 5.1954e-02, -4.2236e-03, 3.4595e-03, 9.4064e-03, -8.4772e-04, -6.2119e-04),
    6: (-8.4833, -6.2508e-02, -1.0093e-02, 1.8456e-03, -1.6097e-03, 9.3955e-04, 0.0),
    7: (0.16343, -4.4054e-03, 9.0358e-04, 8.8614e-04, 6.0077e-04, 3.1473e-04, 0.0),
    8: (-0.058095, 4.2933e-03, 2.752e-03, 9.7286e-04, 4.8845e-04, 2.5762e-04, 0.0),
    9: (-2.6694, -1.7682e-02, -1.7749e-03, -5.8251e-04, 4.3308e-04, 6.7214e-05, 0.0),
    10: (-25.237, -4.6076e-02, 3.4302e-03, 4.4423e-04, -6.848e-05, 4.8582e-06, 0.0),
    11: (-5.2835, -4.1182e-02, 6.7167e-03, -5.34e-04, 1.2154e-05, 1.093e-06, -1.58e-07),
    12: (-1.0, -6.2474e-03, 1.9342e-03, -1.1728e-04, -8.4819e-07, 2.0601e-06, 0.0),
    13: (-100.0, 3.949e-03, -2.1368e-04, -2.3993e-05, -5.0626e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9128264B2/embodiment-3")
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
