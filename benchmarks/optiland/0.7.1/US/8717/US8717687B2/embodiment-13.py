"""US8717687B2/embodiment-13: miniature camera lens, 5 elements, 3.63 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.63 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.197, None),  # 1: stop
    (1.79671, 0.439, (1.544, 55.9)),
    (11.1496, 0.164, None),
    (4.8503, 0.25, (1.634, 23.8)),
    (2.13388, 0.273, None),  # 5
    (3.9947, 0.459, (1.544, 55.9)),
    (28.6677, 0.565, None),
    (-4.2246, 0.602, (1.544, 55.9)),
    (-0.77002, 0.12, None),
    (-3.5884, 0.481, (1.535, 56.3)),  # 10
    (0.98604, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.70206, -3.35138e-02, 4.84306e-02, -1.33634e-01, 1.33621e-01, -6.5907e-02, 2.29124e-04),
    3: (-1.0, -4.09218e-02, 6.67691e-02, -4.94156e-02, -1.21779e-01, 2.47219e-01, -1.43344e-01),
    4: (-1.18173, -1.54228e-01, 3.2335e-01, -3.8183e-01, 2.02706e-01, 2.36016e-02, -5.96943e-02),
    5: (0.943766, -1.82302e-01, 3.04325e-01, -2.39025e-01, 4.33557e-02, 7.37015e-02, -4.46568e-02),
    6: (-11.3342, -1.12473e-01, 1.06037e-01, -1.89577e-01, 2.0099e-01, -8.75829e-02, 1.24009e-02),
    7: (-1.0, -7.79088e-02, -1.2045e-03, -1.9137e-02, -1.33564e-02, 1.34586e-02, -1.12414e-03),
    8: (-1.0, -6.82607e-02, 3.89483e-02, -1.52843e-02, -9.32455e-03, 4.17102e-04, 2.55788e-04),
    9: (-3.55942, -1.13586e-01, 7.60588e-02, -3.65916e-02, 1.73638e-02, -4.3545e-03, 4.4907e-04),
    10: (-35.015, -3.86158e-02, -3.41938e-02, 2.35716e-02, -4.73971e-03, 3.09165e-04, 2.80743e-06),
    11: (-8.04447, -6.24409e-02, 1.71128e-02, -4.26117e-03, 5.65201e-04, -3.05712e-05, -2.10732e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-13")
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
