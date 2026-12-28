"""US8385006B2/embodiment-9: miniature camera lens, 6 elements, 4.98 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.98 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.19443, 0.753, (1.544, 55.9)),  # 1
    (-7.6164, 0.05, None),
    (INF, 0.11, None),  # 3: stop
    (-26.0968, 0.321, (1.614, 25.6)),
    (4.5566, 0.651, None),  # 5
    (-2.86213, 0.3, (1.614, 25.6)),
    (-3.7081, 0.278, None),
    (-3.5477, 0.787, (1.583, 30.2)),
    (-1.37413, 0.05, None),
    (2.17541, 0.378, (1.632, 23.4)),  # 10
    (1.17976, 0.846, None),
    (36.1925, 0.555, (1.632, 23.4)),
    (5.323, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.251, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.756384, -5.26461e-03, -2.20417e-02, 1.24804e-02, -2.21777e-02, 0.0, 0.0),
    2: (-45.8833, -4.82011e-02, -3.45321e-02, 1.2858e-02, -3.06938e-03, -3.25773e-04, 0.0),
    4: (-100.0, 2.71727e-03, -2.1717e-02, 2.95137e-02, 1.31657e-03, -9.63819e-04, 0.0),
    5: (-13.1337, 4.98945e-02, -3.34814e-03, 4.92489e-03, 1.00627e-02, 4.14908e-04, 0.0),
    6: (-6.82619, -5.91562e-02, -4.10717e-03, 3.03064e-03, -3.0348e-03, 4.13012e-04, 0.0),
    7: (0.0964543, -2.85195e-04, 1.64971e-04, 1.61449e-05, -1.742e-04, 0.0, 0.0),
    8: (0.0120215, 1.79641e-04, -7.43378e-04, -4.5062e-04, -1.84981e-05, 0.0, 0.0),
    9: (-2.24868, -2.18579e-02, -2.05121e-03, -5.66288e-04, 4.08493e-04, 5.64212e-05, 0.0),
    10: (-14.1219, -4.91395e-02, 3.65022e-03, 4.63033e-04, -6.10779e-05, 5.74835e-06, 0.0),
    11: (-4.73865, -3.67593e-02, 6.12007e-03, -5.94934e-04, 8.96944e-06, 2.47353e-06, 0.0),
    12: (-1.0, -4.59986e-03, 9.37229e-04, -7.38096e-06, -1.21675e-05, 0.0, 0.0),
    13: (1.49423, -3.19344e-02, 2.51865e-03, 7.15866e-05, -2.06759e-05, -4.87548e-07, 5.96384e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8385006B2/embodiment-9")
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
