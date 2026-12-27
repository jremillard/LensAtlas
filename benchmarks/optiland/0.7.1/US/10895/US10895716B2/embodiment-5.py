"""US10895716B2/embodiment-5: miniature camera lens, 7 elements, 6 mm, f/2.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6 / 2.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.704, None),  # 1: stop
    (1.656, 1.132, (1.536, 56.1)),
    (-14.085, 0.063, None),
    (-12.231, 0.221, (1.641, 19.4)),
    (4.666, 0.43, None),  # 5
    (-200.0, 0.317, (1.564, 30.2)),
    (9.366, 0.122, None),
    (INF, 0.233, None),
    (-35.642, 0.261, (1.641, 19.4)),
    (200.0, 0.037, (1.537, 43.9)),  # 10
    (-7.411, 0.331, (1.594, 26)),
    (-10.234, 1.346, None),
    (-3.981, 0.417, (1.641, 19.4)),
    (47.355, 0.28, None),
    (INF, 0.21, (1.508, 64.2)),  # 15
    (INF, 0.318, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.15023, 1.4292e-03, -2.0639e-04, 7.2692e-04, -2.2495e-03, 2.0353e-03, -6.7187e-04, 0.0, 0.0, 0.0),
    3: (-66.968, 1.3512e-04, 6.9287e-02, -1.134e-01, 7.6176e-02, -2.4648e-02, 3.2459e-03, 0.0, 0.0, 0.0),
    4: (80.527, 5.9041e-02, 1.2622e-01, -2.0185e-01, 1.001e-01, -1.196e-02, -1.2427e-03, 0.0, 0.0, 0.0),
    5: (4.7208, 7.9406e-02, 1.4861e-01, -1.2427e-01, 6.8632e-02, -8.3366e-02, 5.4755e-02, 0.0, 0.0, 0.0),
    6: (-40.405, -6.4832e-02, 2.9134e-01, -2.0304e-01, 1.6803e-02, 3.7558e-02, -1.8025e-02, 0.0, 0.0, 0.0),
    7: (-58.976, -1.6273e-01, 3.2625e-01, -2.9895e-01, 1.5276e-01, -1.1819e-01, 4.2151e-02, 0.0, 0.0, 0.0),
    9: (-45.176, -1.9796e-01, 1.0498e-01, 1.7018e-02, -9.167e-02, -1.198e-01, 9.9551e-02, 0.0, 0.0, 0.0),
    10: (-99.0, -1.4148e-01, 9.1416e-02, 1.0549e+00, -2.43e+00, 2.0444e+00, -7.5339e-01, 1.0241e-01, 0.0, 0.0),
    11: (33.816, 1.3894e-01, 4.8301e-01, -1.7127e+00, 1.744e+00, -6.7223e-01, 6.6647e-02, 0.0, 0.0, 0.0),
    12: (12.901, -4.1665e-02, 3.4795e-02, -6.721e-02, 3.3697e-02, 2.1995e-02, -2.2948e-02, 5.4037e-03, 0.0, 0.0),
    13: (-68.711, -2.6122e-01, 3.8392e-01, -4.1668e-01, 3.114e-01, -1.5516e-01, 4.9706e-02, -9.7102e-03, 1.048e-03, -4.7849e-05),
    14: (99.0, -1.731e-01, 2.0356e-01, -1.7348e-01, 9.9464e-02, -3.841e-02, 9.7855e-03, -1.5826e-03, 1.4828e-04, -6.1288e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-5")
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
