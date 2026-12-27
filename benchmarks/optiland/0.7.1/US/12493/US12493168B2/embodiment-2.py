"""US12493168B2/embodiment-2: miniature camera lens, 7 elements, 1.87 mm, f/1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.87 / 1.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.1257, 1.0, (1.804, 46.6)),  # 1
    (5.9355, 4.646, None),
    (-9.7465, 0.7, (1.544, 56)),
    (6.9299, 1.6, None),
    (INF, 0.548, None),  # 5
    (18.5625, 3.0, (1.639, 23.5)),
    (-11.8296, 0.1, None),
    (INF, 7.05, (1.804, 46.6)),
    (INF, 0.263, None),
    (INF, -0.163, None),  # 10: stop
    (4.6127, 0.901, (1.544, 56)),
    (-6.9144, 0.2, None),
    (8.118, 1.071, (1.66, 20.4)),
    (2.3044, 0.3, None),
    (4.6119, 1.3, (1.544, 56)),  # 15
    (-9.808, 0.2, None),
    (INF, 0.39, None),
    (3.2636, 1.4, (1.639, 23.5)),
    (3.1417, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 20
    (INF, 1.21, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 8.896625e-03, -1.267926e-03, 1.132222e-04, -6.21596e-06, 2.163596e-07, -4.685529e-09, 5.759366e-11, -3.05661e-13, 0.0),
    4: (0.0, 6.865797e-03, -7.123802e-04, -6.806527e-05, 2.001524e-05, -1.719369e-06, 7.177252e-08, -1.239284e-09, -3.401103e-11, 0.0),
    6: (0.0, -3.931661e-03, 3.003826e-04, -1.164083e-04, 1.518822e-05, -7.862445e-07, 1.723944e-09, 1.28916e-09, 5.81309e-11, 0.0),
    7: (6.7085, -1.781031e-03, 1.727944e-04, -6.218895e-05, 1.366894e-05, -1.594372e-06, 1.06047e-07, -3.804826e-09, 0.0, 0.0),
    11: (-3.05207, 3.948954e-03, -8.220145e-04, -4.81149e-06, -3.807537e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (10.7387, -8.517317e-04, 3.307983e-03, -1.225497e-03, 2.759358e-04, -1.349028e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-13.7044, -2.694057e-02, 4.087835e-03, -8.016566e-04, 1.499669e-05, 1.377305e-04, -3.905487e-05, 3.146206e-06, 0.0, 0.0),
    14: (0.0, -4.126876e-02, 4.945868e-03, -1.505675e-03, -1.952128e-04, 3.271479e-04, -1.532366e-04, 3.816157e-05, -5.046356e-06, 2.646362e-07),
    15: (0.0, -1.3437e-03, 5.165368e-03, -2.685407e-03, 1.047833e-03, -3.720455e-04, 9.439707e-05, -1.422494e-05, 9.101918e-07, 0.0),
    16: (0.0, -4.253913e-02, 2.205385e-02, -8.359362e-03, 2.943962e-03, -7.574378e-04, 1.31909e-04, -1.55804e-05, 9.330806e-07, 3.395892e-09),
    18: (0.0, -5.395678e-02, 1.244443e-02, -5.833802e-03, 2.904706e-03, -1.081639e-03, 2.523581e-04, -3.368902e-05, 1.937858e-06, 0.0),
    19: (0.0, -2.701645e-02, -7.180095e-04, 1.654291e-03, -6.43505e-04, 1.494689e-04, -2.344785e-05, 2.366525e-06, -1.36654e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 11, 5: 13, 6: 15, 7: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12493168B2/embodiment-2")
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
