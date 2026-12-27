"""US9366841B2/example-8: miniature camera lens, 6 elements, 3.56 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.56 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (2.171, 0.536, (1.535, 56.1)),
    (-16.716, 0.068, None),
    (2.32, 0.324, (1.6355, 24)),
    (1.345, 0.326, None),  # 5
    (2.849, 0.493, (1.535, 56.1)),
    (-102.129, 0.199, None),
    (-1.11, 0.366, (1.6355, 24)),
    (-1.971, 0.029, None),
    (1.932, 0.56, (1.535, 56.1)),  # 10
    (-1.937, 0.107, None),
    (-3.634, 0.511, (1.535, 56.1)),
    (1.671, 0.13, None),
    (INF, 0.145, (1.5168, 64.2)),
    (INF, 0.895, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.783e-03, 7.62e-02, -3.686e-01, 8.5e-01, -1.015e+00, 4.39e-01, 0.0),
    3: (0.0, -5.979e-02, 2.75e-01, -6.564e-01, 6.601e-01, -5.199e-01, 2.507e-01, 0.0),
    4: (-28.76, 5.087e-02, -1.171e-01, 1.793e-01, -5.658e-01, 4.08e-01, 0.0, 0.0),
    5: (-5.319, -3.335e-02, 1.622e-01, -3.286e-01, 1.376e-01, -7.74e-02, 5.504e-02, 1.64e-02),
    6: (0.0, -1.151e-01, 3.794e-03, 5.356e-02, -1.007e-01, 2.535e-02, 0.0, 0.0),
    7: (0.0, -7.498e-02, 7.839e-02, -2.25e-01, 6.004e-02, 9.249e-02, 5.964e-02, -8.689e-02),
    8: (0.0, 4.826e-01, -1.856e-01, 1.117e-01, 3.185e-02, -6.741e-02, 4.585e-02, 0.0),
    9: (-1.101, -3.279e-02, 1.545e-01, 1.219e-03, -3.334e-02, 2.019e-03, 0.0, 0.0),
    10: (-5.408, -1.433e-01, 9.097e-02, -6.151e-02, -3.529e-03, 4.316e-03, 1.057e-03, 0.0),
    11: (-25.14, 9.315e-02, -5.986e-02, -7.744e-03, 7.412e-03, -4.403e-04, 4.173e-05, 0.0),
    12: (-0.5128, -2.589e-02, 1.454e-02, 3.123e-03, -1.086e-03, -7.293e-05, 4.243e-05, -4.097e-06),
    13: (-16.25, -6.236e-02, 1.459e-02, -3.8e-03, 3.424e-04, 8.079e-05, -2.832e-05, 2.256e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366841B2/example-8")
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
