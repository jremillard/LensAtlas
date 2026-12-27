"""US11092785B2/embodiment-8: miniature camera lens, 5 elements, 3.63 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.63 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (1.317, 0.578, (1.545, 56.1)),
    (6.572, 0.084, None),
    (110.524, 0.231, (1.669, 19.5)),
    (5.026, 0.163, None),  # 5
    (INF, 0.155, None),
    (-16.019, 0.369, (1.566, 37.4)),
    (-12.037, 0.44, None),
    (3.868, 0.364, (1.566, 37.4)),
    (7.446, 0.299, None),  # 10
    (3.134, 0.646, (1.534, 55.9)),
    (1.394, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.09659, -1.2079e-02, 5.0041e-02, -1.4648e-01, 9.215e-02, 2.4061e-02, -1.0582e-01, -6.973e-03, 0.0, 0.0),
    3: (10.907, -1.2199e-01, -2.0155e-01, 1.6217e+00, -5.0937e+00, 8.4118e+00, -7.288e+00, 2.5426e+00, 0.0, 0.0),
    4: (96.462, -1.1045e-01, 1.3363e-01, 1.4066e+00, -5.652e+00, 1.0654e+01, -1.004e+01, 3.7567e+00, 0.0, 0.0),
    5: (-16.875, -6.9775e-03, 4.6091e-01, -8.7789e-01, 2.8672e+00, -6.3912e+00, 8.0849e+00, -4.0225e+00, 0.0, 0.0),
    7: (99.0, -2.7128e-01, 2.8499e-01, -1.906e+00, 7.824e+00, -1.804e+01, 2.1096e+01, -9.4989e+00, 0.0, 0.0),
    8: (38.335, -1.9361e-01, -4.2652e-01, 2.3124e+00, -7.1301e+00, 1.3704e+01, -1.6361e+01, 1.1612e+01, -4.2681e+00, 5.7467e-01),
    9: (-11.516, 3.7036e-02, -4.0542e-01, 9.0564e-01, -1.4907e+00, 1.5288e+00, -1.0355e+00, 4.5276e-01, -1.1214e-01, 1.1672e-02),
    10: (-96.087, -4.197e-02, -9.3767e-02, 2.9072e-01, -4.42e-01, 3.4185e-01, -1.4588e-01, 3.5181e-02, -4.514e-03, 2.4003e-04),
    11: (-1.6185, -4.6586e-01, 2.2428e-01, -1.2614e-02, -2.6219e-02, 1.1718e-02, -2.498e-03, 3.0096e-04, -1.9701e-05, 5.4571e-07),
    12: (-1.0001, -3.9019e-01, 2.7896e-01, -1.6274e-01, 6.7029e-02, -1.8263e-02, 3.1566e-03, -3.2907e-04, 1.8767e-05, -4.485e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092785B2/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
