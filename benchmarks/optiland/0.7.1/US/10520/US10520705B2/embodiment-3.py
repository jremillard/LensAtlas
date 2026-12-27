"""US10520705B2/embodiment-3: miniature camera lens, 6 elements, 4.65 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.65 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.57, None),  # 1: stop
    (1.709, 0.823, (1.545, 56.1)),
    (10.136, 0.097, None),
    (133.814, 0.243, (1.66, 20.4)),
    (5.365, 0.241, None),  # 5
    (INF, 0.159, None),
    (9.656, 0.324, (1.614, 26)),
    (6.528, 0.19, None),
    (58.971, 0.265, (1.614, 26)),
    (-58.176, 0.475, None),  # 10
    (4.196, 0.661, (1.544, 56)),
    (-9.519, 0.411, None),
    (7.774, 0.377, (1.534, 55.9)),
    (1.584, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.559, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.41641, -4.4888e-03, 4.7031e-02, -7.2644e-02, 6.0189e-02, -2.4473e-02, 2.9938e-03, 0.0, 0.0, 0.0),
    3: (0.0, -5.2877e-02, 5.9565e-02, -4.6739e-02, 1.8085e-02, -3.6047e-03, 0.0, 0.0, 0.0, 0.0),
    4: (27.712, -5.3337e-02, 1.4076e-01, -1.0352e-01, 3.4256e-02, 4.5176e-03, -2.4229e-03, 0.0, 0.0, 0.0),
    5: (6.5756, -1.6821e-02, 1.2598e-01, -1.3086e-01, 1.406e-01, -1.0546e-01, 4.3727e-02, 0.0, 0.0, 0.0),
    7: (48.086, -1.4028e-01, 1.2888e-01, -2.7529e-01, 2.9901e-01, -1.9404e-01, 5.641e-02, 0.0, 0.0, 0.0),
    8: (9.0631, -1.6269e-01, 1.4324e-01, -1.7124e-01, 9.8495e-02, -4.1195e-02, 1.1353e-02, 0.0, 0.0, 0.0),
    9: (60.0, -1.7583e-01, 3.7559e-02, 1.8449e-01, -2.4866e-01, 1.2818e-01, -2.4761e-02, 0.0, 0.0, 0.0),
    10: (-32.317, -1.7032e-01, 6.6567e-02, 1.9387e-02, -3.7782e-03, -9.6822e-03, 4.281e-03, -5.3139e-04, 0.0, 0.0),
    11: (-0.34038, -1.0584e-02, -5.3928e-02, 4.4015e-02, -2.0163e-02, 4.9902e-03, -5.8486e-04, 1.3689e-05, 3.0324e-06, -1.9732e-07),
    12: (-71.308, 7.7969e-02, -9.8597e-02, 6.4646e-02, -2.592e-02, 6.4803e-03, -1.0067e-03, 9.2524e-05, -4.4534e-06, 8.1349e-08),
    13: (-18.363, -2.3864e-01, 1.0005e-01, -1.6435e-02, 3.9421e-05, 3.8069e-04, -5.5434e-05, 3.2113e-06, -5.5618e-08, -8.7213e-10),
    14: (-7.0975, -1.4081e-01, 6.2793e-02, -1.7855e-02, 3.343e-03, -4.3543e-04, 3.9745e-05, -2.3939e-06, 8.4449e-08, -1.3288e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-3")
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
