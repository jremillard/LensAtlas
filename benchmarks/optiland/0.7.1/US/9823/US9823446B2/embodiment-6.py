"""US9823446B2/embodiment-6: miniature camera lens, 6 elements, 4.09 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.09 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.455, 0.577, (1.544, 55.9)),
    (9.02, 0.028, None),
    (INF, 0.025, None),
    (-19.098, 0.24, (1.64, 23.3)),  # 5
    (7.04, 0.399, None),
    (23.261, 0.313, (1.64, 23.3)),
    (21.169, 0.406, None),
    (-1.704, 0.412, (1.544, 55.9)),
    (-1.19, 0.05, None),  # 10
    (3.012, 0.32, (1.64, 23.3)),
    (2.363, 0.401, None),
    (3.534, 0.38, (1.544, 55.9)),
    (1.557, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),  # 15
    (INF, 0.619, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.21067, -1.699e-02, 7.8771e-02, -2.4746e-01, 3.3585e-01, -1.9392e-01, 0.0, 0.0),
    3: (-5.6569, -7.7776e-02, -1.2742e-01, 6.7762e-01, -1.1106e+00, 8.0436e-01, -2.3147e-01, 0.0),
    5: (-90.0, -7.3328e-02, -2.3323e-02, 7.5794e-01, -1.5114e+00, 1.2892e+00, -3.8145e-01, 0.0),
    6: (-25.675, 5.2741e-04, 8.7884e-02, 1.7598e-01, -4.5486e-01, 3.5743e-01, 8.2134e-04, 0.0),
    7: (-89.994, -2.366e-01, 4.5042e-01, -2.5429e+00, 6.8301e+00, -1.0414e+01, 8.2898e+00, -2.6002e+00),
    8: (-16.435, -1.4887e-01, 2.1562e-01, -8.7785e-01, 1.6806e+00, -1.8291e+00, 1.0625e+00, -2.3565e-01),
    9: (-4.1629, 3.8475e-03, 8.923e-02, -1.0692e-01, 4.6517e-02, -6.4329e-03, 0.0, 0.0),
    10: (-1.679, 2.5395e-02, -9.5194e-03, 4.9179e-03, 5.5155e-02, -5.4968e-02, 1.9007e-02, -2.298e-03),
    11: (-7.3615, -1.0796e-01, 4.0729e-02, -3.2408e-02, 8.2337e-03, -5.943e-04, 0.0, 0.0),
    12: (-23.154, -5.8209e-02, -2.1011e-03, 9.1179e-03, -1.0066e-02, 4.5659e-03, -8.7087e-04, 5.8567e-05),
    13: (-90.0, -2.8589e-01, 1.6516e-01, -5.7829e-02, 1.5191e-02, -2.7791e-03, 2.9787e-04, -1.3752e-05),
    14: (-12.489, -1.6547e-01, 9.4166e-02, -4.0983e-02, 1.2568e-02, -2.4608e-03, 2.6734e-04, -1.2035e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823446B2/embodiment-6")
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
