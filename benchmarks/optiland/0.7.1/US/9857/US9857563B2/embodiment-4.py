"""US9857563B2/embodiment-4: miniature camera lens, 6 elements, 6.04 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.04 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.538, None),  # 1
    (1.402, 0.95, (1.544, 55.9)),
    (-10.417, 0.068, None),
    (-3.159, 0.22, (1.66, 20.4)),
    (-11.349, 0.205, None),  # 5: stop
    (-79.372, 0.274, (1.639, 23.5)),
    (3.577, 0.317, None),
    (-29.987, 0.296, (1.66, 20.4)),
    (-5.791, 0.04, None),
    (-4.597, 0.24, (1.544, 55.9)),  # 10
    (50948.077, 1.193, None),
    (-3.453, 0.762, (1.544, 55.9)),
    (-16.596, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.22, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.26457, 9.3476e-03, -3.5431e-03, 1.9851e-02, -2.0895e-02, 8.8661e-03, 0.0, 0.0),
    3: (47.747, 2.1279e-01, -5.043e-01, 6.6589e-01, -4.0011e-01, 8.036e-02, 0.0, 0.0),
    4: (-90.0, 2.2047e-01, -4.481e-01, 6.1627e-01, -2.2708e-01, -1.45e-01, 5.8793e-02, 0.0),
    5: (15.289, 5.0024e-01, -1.462e+00, 4.5079e+00, -8.3816e+00, 9.7058e+00, -4.9947e+00, 0.0),
    6: (24.03, 3.6323e-02, -6.346e-01, 2.7155e+00, -4.2966e+00, 2.8678e+00, 1.1037e+00, -1.9722e+00),
    7: (-10.968, -7.9371e-02, -5.5805e-01, 2.6966e+00, -6.7198e+00, 1.0992e+01, -1.0589e+01, 4.7382e+00),
    8: (-61.906, -1.0285e-01, -6.9297e-01, -4.0509e-02, 2.1208e+00, -5.1283e+00, 5.824e+00, -1.8045e+00),
    9: (-88.802, -5.2138e-01, 2.1611e+00, -8.8605e+00, 1.8645e+01, -2.1161e+01, 1.2487e+01, -2.915e+00),
    10: (21.0, -7.4742e-01, 4.1361e+00, -1.2287e+01, 2.1316e+01, -2.0966e+01, 1.0563e+01, -2.0395e+00),
    11: (76.378, -2.2669e-01, 1.1924e+00, -2.3389e+00, 2.539e+00, -1.6292e+00, 5.7743e-01, -8.7253e-02),
    12: (-40.573, -2.3017e-01, 2.5368e-01, -1.5875e-01, 6.0433e-02, -1.3634e-02, 1.6882e-03, -8.8511e-05),
    13: (-35.331, -1.6305e-01, 1.0135e-01, -3.4598e-02, 4.6459e-03, 3.7914e-04, -2.0255e-04, 1.9772e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857563B2/embodiment-4")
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
