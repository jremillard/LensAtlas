"""US10386605B2/embodiment-1: camera lens, 5 elements, 10 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.517, 64.2)),  # 1
    (INF, 1.027, None),
    (INF, -0.727, None),  # 3: stop
    (2.583, 2.335, (1.544, 55.9)),
    (-175.942, 0.346, None),  # 5
    (-2.232, 0.4, (1.66, 20.4)),
    (-6.368, 0.165, None),
    (9.73, 0.494, (1.66, 20.4)),
    (-19.22, 0.375, None),
    (-2.008, 0.511, (1.66, 20.4)),  # 10
    (-2.671, 0.057, None),
    (95.59, 0.4, (1.544, 55.9)),
    (14.661, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 5.1, (1.517, 64.2)),
    (INF, 0.635, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.34365, -2.3887e-03, 1.2932e-05, -2.8993e-04, 7.6825e-05, -1.4469e-05, 0.0),
    5: (-99.0, 2.2264e-02, -9.0703e-04, -1.2118e-02, 8.9939e-03, -1.887e-03, 0.0),
    6: (-13.577, 1.0524e-01, -1.2145e-01, 6.5451e-02, -1.4092e-02, 4.2756e-04, 0.0),
    7: (-56.125, 3.2089e-01, -4.702e-01, 4.2664e-01, -2.634e-01, 1.0189e-01, -1.7223e-02),
    8: (28.814, 1.328e-01, -3.5569e-01, 3.8286e-01, -2.6949e-01, 1.1273e-01, -1.925e-02),
    9: (41.023, 7.4403e-03, -1.1714e-01, 1.2701e-01, -3.9988e-02, -5.3049e-03, 4.2574e-03),
    10: (-3.2155, 6.1164e-02, -1.4157e-01, 2.1595e-01, -1.417e-01, 4.2022e-02, -4.7881e-03),
    11: (-1.8979, 3.1725e-02, -1.7387e-02, 3.2344e-02, -2.8165e-02, 1.091e-02, -1.6218e-03),
    12: (89.439, -1.4698e-01, 1.0666e-01, -8.9684e-02, 4.1819e-02, -7.7463e-03, 3.9728e-04),
    13: (72.076, -1.1214e-01, 6.5071e-02, -4.6684e-02, 2.243e-02, -5.6644e-03, 5.8335e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10386605B2/embodiment-1")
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
