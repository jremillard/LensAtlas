"""US11686922B2/embodiment-3: wide-angle lens, 7 elements, 3.84 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.84 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-21.04, 0.565, (1.545, 56.1)),  # 1
    (60.786, 0.053, None),
    (1.758, 0.33, (1.587, 28.3)),
    (1.935, 0.336, None),
    (INF, 0.075, None),  # 5: stop
    (13.865, 0.854, (1.544, 56)),
    (-2.524, -0.185, None),
    (INF, 0.71, None),
    (-3.165, 0.36, (1.669, 19.5)),
    (-12.495, 0.18, None),  # 10
    (-3.104, 1.061, (1.544, 56)),
    (-1.003, 0.03, None),
    (2.077, 0.512, (1.544, 56)),
    (0.967, 0.53, None),
    (-35.851, 0.54, (1.566, 37.4)),  # 15
    (7.325, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.281, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (43.905, 6.6871e-02, -2.9596e-02, 1.2122e-02, -3.4378e-03, 6.2887e-04, -6.7236e-05, 3.1661e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 7.8683e-02, -9.5338e-02, 8.0245e-02, -4.5332e-02, 1.6662e-02, -3.812e-03, 4.9261e-04, -2.742e-05, 0.0, 0.0, 0.0),
    3: (-3.9509, 4.63e-02, -1.0534e-01, 4.0622e-02, 2.8035e-03, -2.6941e-03, 5.5427e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.6898, -2.5825e-02, 9.0859e-02, -3.2463e-01, 5.386e-01, -4.289e-01, 1.5303e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (3.5684, -1.3462e-02, -1.5095e-02, -4.1393e-03, 1.7631e-02, -6.123e-02, 3.9732e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.8493, -3.8467e-02, -4.928e-02, 1.3993e-01, -2.563e-01, 2.5081e-01, -1.3071e-01, 2.7097e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.6393e-01, 3.9842e-02, -3.9212e-02, 8.1706e-02, -6.3317e-02, 2.2712e-02, -2.3799e-03, -2.9807e-04, 0.0, 0.0, 0.0),
    10: (0.0, -5.5515e-02, -7.1316e-02, 7.8743e-02, -1.029e-02, -2.5557e-02, 1.8817e-02, -6.02e-03, 9.8064e-04, -6.7824e-05, 0.0, 0.0),
    11: (-0.85505, 1.2712e-01, -2.1539e-01, 1.5293e-01, -1.8888e-02, -3.849e-02, 2.6894e-02, -8.1891e-03, 1.2431e-03, -7.6323e-05, 0.0, 0.0),
    12: (-4.6473, -1.8297e-01, 1.8218e-01, -1.5768e-01, 9.5961e-02, -3.5896e-02, 8.2584e-03, -1.1549e-03, 9.0656e-05, -3.0697e-06, 0.0, 0.0),
    13: (-5.945, -8.2553e-02, 3.2313e-02, -8.1653e-03, 1.4295e-03, -1.8343e-04, 1.7226e-05, -1.1091e-06, 4.2891e-08, -7.376e-10, 0.0, 0.0),
    14: (-5.1973, -4.0901e-02, 2.9467e-02, -1.5137e-02, 5.1622e-03, -1.2022e-03, 1.9416e-04, -2.1739e-05, 1.65e-06, -8.0625e-08, 2.279e-09, -2.822e-11),
    15: (35.199, 4.3665e-02, -8.893e-03, -1.5439e-03, 1.0436e-03, -2.2731e-04, 2.7886e-05, -2.1208e-06, 1.0149e-07, -2.9621e-09, 4.8018e-11, -3.3139e-13),
    16: (-1.9462, 2.2659e-02, -1.5718e-02, 4.645e-03, -9.0225e-04, 1.2063e-04, -1.1061e-05, 6.8837e-07, -2.846e-08, 7.4582e-10, -1.117e-11, 7.2487e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11686922B2/embodiment-3")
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
