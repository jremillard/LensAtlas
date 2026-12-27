"""US8611023B2/embodiment-5: miniature camera lens, 5 elements, 3.88 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.88 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.85449, 0.434, (1.544, 55.9)),  # 1
    (-18.3257, -0.046, None),
    (INF, 0.185, None),  # 3: stop
    (-2.62714, 0.275, (1.634, 23.8)),
    (-10.6838, 0.137, None),  # 5
    (1.71959, 0.388, (1.544, 55.9)),
    (1.88518, 0.775, None),
    (18.7266, 0.665, (1.544, 55.9)),
    (-1.98502, 0.353, None),
    (-23.2554, 0.335, (1.53, 55.8)),  # 10
    (1.48534, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.04133, -3.72709e-02, -5.7089e-02, -2.01721e-01, 1.451e-01, -6.47158e-02, 0.0),
    2: (0.252259, -1.62365e-01, -7.00355e-02, 2.03786e-01, -2.2583e-01, 6.09088e-02, 0.0),
    4: (-14.7225, 1.25808e-01, -4.05603e-02, 2.55327e-01, -2.44271e-01, 7.67983e-02, 0.0),
    5: (-24.5788, 2.19168e-01, 1.90717e-02, -3.26648e-02, -1.3993e-01, 1.18929e-01, 0.0),
    6: (1.20193, -1.97406e-01, 1.40958e-01, -2.16976e-01, 1.47844e-01, -8.08689e-02, 0.0),
    7: (-0.337885, -1.03159e-01, 3.99708e-02, 1.63057e-02, -5.11385e-02, 2.06055e-02, 0.0),
    8: (-1.0, 5.6689e-04, 3.24355e-02, -6.77651e-02, 3.99654e-02, -8.69691e-03, -6.58077e-04),
    9: (-7.51156, 3.1154e-02, -1.64369e-02, -6.12682e-03, 4.00683e-03, 1.13484e-03, -6.09007e-04),
    10: (58.2839, -1.01482e-01, -4.08179e-02, 3.02361e-02, -2.33927e-03, -3.06772e-04, -6.69366e-05),
    11: (-4.55709, -1.21442e-01, 3.93112e-02, -1.18864e-02, 2.58909e-03, -3.25976e-04, 1.61496e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8611023B2/embodiment-5")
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
