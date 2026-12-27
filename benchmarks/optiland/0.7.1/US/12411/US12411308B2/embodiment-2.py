"""US12411308B2/embodiment-2: wide-angle lens, 6 elements, 1.6 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.6 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-19.773, 1.537, (1.544, 56)),  # 1
    (2.041, 1.891, None),
    (-37.686, 3.032, (1.661, 20.4)),
    (-9.372, 0.809, None),
    (INF, 0.074, None),  # 5: stop
    (-13.62, 0.815, (1.806, 40.7)),
    (-6.293, 0.04, None),
    (2.168, 1.52, (1.544, 56)),
    (-2.129, 0.103, None),
    (-1.838, 1.172, (1.661, 20.4)),  # 10
    (12.301, 0.042, None),
    (2.05, 0.888, (1.544, 56)),
    (3.512, 0.526, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.877, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (7.3631, 3.4251e-03, -1.543e-04, 5.2803e-06, -1.0809e-07, 1.2384e-09, -5.0892e-12, 0.0),
    2: (-0.85693, 4.6821e-03, 1.5062e-03, 2.3959e-04, -3.4239e-05, 7.2912e-06, -1.2228e-06, 0.0),
    3: (26.441, -1.4467e-02, 1.7731e-03, -7.7514e-04, 4.3488e-05, 2.9361e-05, -3.6805e-06, 0.0),
    4: (15.74, 7.9229e-03, -2.9248e-03, 6.7067e-05, 4.3231e-04, -2.018e-04, 2.3532e-05, 0.0),
    6: (0.0, 3.2489e-02, -2.0378e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 1.4854e-03, -1.0157e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-2.6116, -1.427e-02, -9.7908e-04, -1.3066e-03, -1.8433e-03, 1.1264e-03, -9.147e-05, 0.0),
    9: (0.06763, -1.6687e-02, 1.4355e-02, -2.0293e-03, 1.0247e-03, -2.1187e-04, 4.794e-05, 0.0),
    10: (-4.2512, -1.2574e-02, -8.4726e-03, 9.5779e-03, -1.4932e-04, -7.4822e-04, 1.492e-04, -2.6438e-05),
    11: (28.26, 3.5761e-02, 6.7284e-05, -3.9852e-04, -2.9977e-04, 1.2385e-04, -4.706e-05, 5.4942e-06),
    12: (-4.9619, -2.1072e-02, 7.5046e-03, -6.6367e-04, 2.0516e-04, -3.6165e-05, -2.2317e-06, 5.5794e-07),
    13: (-5.7951, -3.0853e-02, 3.4841e-03, 1.1506e-03, -4.1726e-04, 1.1857e-05, 2.2161e-05, -2.8203e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411308B2/embodiment-2")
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
