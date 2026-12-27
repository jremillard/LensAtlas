"""US11099359B2/embodiment-4: miniature camera lens, 4 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4049, None),  # 1: stop
    (1.7, 0.8398, (1.546, 54.11)),
    (13.0971, 0.0878, None),
    (-27.0701, 0.212, (1.666, 20.37)),
    (11.4445, 0.3538, None),  # 5
    (INF, 0.4208, (1.666, 20.37)),
    (INF, 0.3148, None),
    (-3.6831, 0.5845, (1.546, 54.11)),
    (-1.5615, 0.0307, None),
    (INF, 0.4398, (1.666, 20.37)),  # 10
    (INF, 0.1775, None),
    (3.0688, 0.4005, (1.546, 54.11)),
    (1.108, 0.4935, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4244, None),  # 15
    (INF, -0.026305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.9004, 7.4427e-03, 7.348e-02, -2.4423e-01, 4.8564e-01, -6.0088e-01, 4.4462e-01, -1.8391e-01, 3.2097e-02, 0.0),
    3: (-0.6, -9.3077e-02, 7.4054e-02, -2.7183e-02, 1.1355e-02, -1.3793e-01, 2.1894e-01, -1.3231e-01, 2.8562e-02, 0.0),
    4: (-0.6, -1.2425e-01, 2.8505e-01, -2.1185e-01, 6.7725e-03, 1.1704e-01, -6.4795e-02, 1.1032e-02, 0.0, 0.0),
    5: (-72.0317, -5.7168e-02, 7.7705e-02, 7.608e-01, -3.1289e+00, 6.1753e+00, -6.8181e+00, 4.0362e+00, -9.916e-01, 0.0),
    6: (21.7973, -1.7696e-01, 2.2162e-01, -1.0172e+00, 2.4454e+00, -3.2881e+00, 2.3079e+00, -6.5615e-01, 0.0, 0.0),
    7: (-14.7928, -9.4618e-02, -9.0425e-02, 3.2244e-01, -7.0499e-01, 9.3907e-01, -7.0587e-01, 2.7959e-01, -4.5476e-02, 0.0),
    8: (0.4312, -3.682e-02, 2.4506e-02, 1.61e-01, -6.4564e-01, 9.8553e-01, -7.4647e-01, 2.8456e-01, -4.4105e-02, 0.0),
    9: (-0.9772, 8.5147e-02, -1.9485e-01, 1.8111e-01, -6.2322e-02, -2.7097e-02, 3.9542e-02, -1.5566e-02, 2.0788e-03, 0.0),
    10: (-6.0, 2.56e-01, -5.1945e-01, 4.2111e-01, -1.9176e-01, 3.5492e-02, 4.6303e-03, -3.1112e-03, 5.5075e-04, -4.6143e-05),
    11: (-6.0, 3.6853e-01, -6.7597e-01, 6.1676e-01, -3.6902e-01, 1.4844e-01, -3.9357e-02, 6.5476e-03, -6.1525e-04, 2.4762e-05),
    12: (-1.2084, -2.0785e-01, -6.1412e-02, 1.3786e-01, -7.2909e-02, 2.0189e-02, -3.2631e-03, 3.0626e-04, -1.5194e-05, 2.9665e-07),
    13: (-5.6853, -1.5925e-01, 6.3226e-02, -1.4808e-02, 3.8052e-03, -1.3948e-03, 3.7395e-04, -5.7186e-05, 4.5587e-06, -1.4793e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-4")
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
