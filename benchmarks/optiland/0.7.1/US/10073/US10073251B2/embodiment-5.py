"""US10073251B2/embodiment-5: miniature camera lens, 6 elements, 4 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.348, 0.578, (1.544, 55.9)),  # 1
    (-8.932, 0.034, None),
    (-8.795, 0.2, (1.66, 20.4)),
    (32.858, 0.365, None),
    (INF, 0.425, None),  # 5: stop
    (2.702, 0.211, (1.66, 20.4)),
    (2.388, 0.404, None),
    (-3.311, 0.379, (1.544, 55.9)),
    (-2.099, 0.03, None),
    (1.283, 0.3, (1.544, 55.9)),  # 10
    (1.38, 0.881, None),
    (-3.965, 0.35, (1.515, 56.5)),
    (4.048, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.233, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.48922, -2.1023e-02, 2.3467e-02, -7.3432e-02, 8.5449e-02, -4.9748e-02, 9.9745e-03, 0.0),
    2: (0.0, -1.6585e-01, 4.1162e-01, -5.0006e-01, 3.2414e-01, -1.1115e-01, 1.5663e-02, 0.0),
    3: (0.0, -2.1045e-01, 5.625e-01, -7.6343e-01, 5.6619e-01, -2.166e-01, 3.4546e-02, 0.0),
    4: (0.0, -1.0134e-01, 1.9893e-01, -3.3478e-01, 3.1833e-01, -1.5285e-01, 3.0052e-02, 0.0),
    6: (0.0, -1.6112e-01, -6.6689e-02, 9.5424e-02, -2.487e-02, 1.5044e-02, -4.5253e-03, 0.0),
    7: (0.0, -1.1948e-01, -1.3031e-01, 1.774e-01, -1.3006e-01, 6.6738e-02, -1.0637e-02, 0.0),
    8: (-86.612, 8.8861e-02, -1.2874e-02, -2.0338e-02, 6.4553e-03, -1.5794e-03, 0.0, 0.0),
    9: (-13.99, -6.7762e-02, 6.9245e-02, 5.5117e-02, -7.1194e-02, 2.497e-02, -3.0087e-03, 0.0),
    10: (-1.0, -2.7696e-01, 1.6298e-01, -1.1021e-01, 4.2739e-02, -7.8456e-03, 5.7013e-04, -5.8819e-06),
    11: (-1.0243, -1.9451e-01, 8.9315e-02, -4.6748e-02, 1.4703e-02, -1.4563e-03, -2.0035e-04, 3.4529e-05),
    12: (-3.3931, -2.8196e-01, 3.0475e-01, -2.0642e-01, 8.7753e-02, -2.1018e-02, 2.5604e-03, -1.2321e-04),
    13: (-3.978, -2.6409e-01, 2.1247e-01, -1.1067e-01, 3.4139e-02, -6.0504e-03, 5.6826e-04, -2.1826e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073251B2/embodiment-5")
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
