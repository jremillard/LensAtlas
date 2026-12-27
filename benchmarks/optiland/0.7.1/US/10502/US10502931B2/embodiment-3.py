"""US10502931B2/embodiment-3: miniature camera lens, 7 elements, 4.11 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.11 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.306, 0.382, (1.584, 28.2)),  # 1
    (-2.675, 0.05, None),
    (1.474, 0.302, (1.559, 40.4)),
    (1.56, 0.334, None),
    (INF, 0.088, None),  # 5: stop
    (2.462, 0.549, (1.544, 55.9)),
    (-4.345, 0.096, None),
    (21.827, 0.394, (1.671, 19.5)),
    (2.861, 0.433, None),
    (-10.651, 0.2, (1.66, 20.3)),  # 10
    (-11.949, 0.055, None),
    (-5.124, 0.461, (1.544, 55.9)),
    (-6.352, 0.419, None),
    (1.775, 1.071, (1.535, 56.3)),
    (1.648, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.606, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-13.154, -2.5338e-03, -2.2152e-03, -2.5777e-04, 2.1883e-04, 0.0, 0.0, 0.0),
    2: (-14.087, -1.5086e-03, -3.3055e-03, -8.3981e-05, 3.4737e-04, 4.8596e-08, 3.7426e-13, 0.0),
    3: (-1.9532, -5.8923e-02, 9.4095e-03, -1.7515e-02, 1.1095e-02, 0.0, 0.0, 0.0),
    4: (-1.6667, -9.3111e-02, -1.837e-02, 3.4194e-03, 1.0318e-02, 2.7972e-12, 0.0, 0.0),
    6: (-2.4426, 3.3758e-02, -6.6234e-02, -1.5445e-02, 1.2373e-02, -3.3411e-12, 0.0, 0.0),
    7: (-90.0, 4.6243e-02, -2.2309e-01, 1.8628e-01, -6.0035e-02, 0.0, 0.0, 0.0),
    8: (-89.999, 1.1116e-01, -3.8574e-01, 4.6494e-01, -2.3077e-01, 4.0717e-02, 0.0, 0.0),
    9: (3.6727, -3.3658e-02, -9.2459e-02, 1.2196e-01, -6.1628e-02, 7.3231e-03, 2.4187e-07, 0.0),
    10: (61.854, 9.8319e-06, -2.7022e-01, 4.222e-01, -2.439e-01, 5.7684e-02, -4.1366e-03, 0.0),
    11: (16.641, -9.5487e-03, -2.1737e-01, 3.0016e-01, -1.7177e-01, 5.7387e-02, -1.0076e-02, 0.0),
    12: (7.507, -6.2799e-02, 3.1826e-01, -3.5999e-01, 2.1046e-01, -5.9915e-02, 6.4471e-03, 0.0),
    13: (-5.5071, -2.8455e-01, 5.0723e-01, -3.6545e-01, 1.4257e-01, -2.7912e-02, 2.0391e-03, 0.0),
    14: (-1.4947, -3.0622e-01, 2.4011e-01, -1.3176e-01, 4.7645e-02, -1.068e-02, 1.3335e-03, -7.054e-05),
    15: (-4.3548, -9.2463e-02, 4.5838e-02, -1.5897e-02, 3.4738e-03, -4.6574e-04, 3.4909e-05, -1.1397e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502931B2/embodiment-3")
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
