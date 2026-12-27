"""US10437017B2/embodiment-10: miniature camera lens, 5 elements, 5.29 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.29 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.431, None),  # 1: stop
    (1.388, 0.683, (1.507, 70.5)),
    (12.273, 0.244, None),
    (-6.844, 0.238, (1.584, 28.2)),
    (4.897, 0.232, None),  # 5
    (INF, 0.08, None),
    (91.466, 0.319, (1.614, 26)),
    (-18.44, 0.916, None),
    (2.457, 0.371, (1.511, 56.8)),
    (1.468, 0.33, None),  # 10
    (4.119, 0.59, (1.614, 26)),
    (5.05, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.684, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.62732, 2.84e-02, 1.6984e-02, 9.9928e-03, -8.3833e-03, 9.7395e-03, 0.0, 0.0),
    3: (11.702, -1.9599e-02, 1.0958e-01, -1.8561e-01, 1.782e-01, -7.4395e-02, 0.0, 0.0),
    4: (-19.845, -1.7953e-02, 2.8851e-01, -5.2021e-01, 4.5124e-01, -1.8233e-01, 0.0, 0.0),
    5: (-50.184, 2.7603e-02, 4.3322e-01, -1.0723e+00, 2.0484e+00, -2.1636e+00, 9.5747e-01, 0.0),
    7: (90.0, -2.0629e-01, 2.7685e-01, -3.1011e-01, 5.2585e-01, -4.7872e-01, 1.4821e-01, 0.0),
    8: (45.81, -1.5789e-01, 2.3261e-01, -2.8e-01, 4.0337e-01, -2.8137e-01, 6.7885e-02, 0.0),
    9: (-0.76297, -2.7473e-01, 1.192e-01, -9.5741e-02, 6.7633e-02, -2.5454e-02, 4.8479e-03, -3.7427e-04),
    10: (-5.3306, -1.1533e-01, 2.0163e-02, 1.9808e-03, -4.7167e-03, 2.4093e-03, -5.4878e-04, 4.5581e-05),
    11: (-14.964, -7.4093e-02, 3.8053e-02, -1.2789e-02, 2.46e-03, -1.9785e-04, -5.6359e-06, 1.1462e-06),
    12: (-20.762, -7.0136e-02, 1.8906e-02, 2.3052e-03, -2.8176e-03, 7.1939e-04, -8.083e-05, 3.4333e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10437017B2/embodiment-10")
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
