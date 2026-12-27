"""US10209489B2/example-3: miniature camera lens, 6 elements, 4.93 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.93 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.848, 0.671, (1.5348, 55.7)),  # 1: stop
    (-68.173, 0.026, None),
    (5.005, 0.197, (1.6422, 22.4)),
    (2.206, 0.46, None),
    (22.302, 0.63, (1.5348, 55.7)),  # 5
    (-8.541, 0.257, None),
    (-2.87, 0.443, (1.5348, 55.7)),
    (-1.837, 0.504, None),
    (-9.145, 0.666, (1.6142, 25.6)),
    (53.875, 0.337, None),  # 10
    (-2.629, 0.6, (1.5348, 55.7)),
    (-49.259, 0.1, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.549, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.396e-04, 8.05e-03, -6.936e-03, 4.2e-03, -2.435e-03, 1.639e-03, -5.211e-06),
    2: (0.0, -4.838e-02, 2.167e-01, -3.661e-01, 3.9e-01, -2.635e-01, 1.082e-01, -2.084e-02),
    3: (0.0, -1.481e-01, 3.349e-01, -4.449e-01, 3.714e-01, -1.63e-01, 2.812e-02, -1.925e-03),
    4: (0.0, -1.027e-01, 1.507e-01, -1.055e-01, 2.266e-02, 6.519e-02, -5.186e-02, 9.364e-03),
    5: (0.0, -5.072e-02, -6.816e-03, -2.708e-02, 5.051e-02, -4.362e-02, 2.477e-02, -5.4e-03),
    6: (0.0, -8.34e-02, 6.691e-04, -5.048e-02, -3.495e-03, 6.64e-02, -4.484e-02, 8.486e-03),
    7: (0.0, -3.956e-02, 1.092e-01, -1.703e-01, 1.235e-01, -3.322e-02, -7.308e-04, 2.653e-04),
    8: (0.0, 2.952e-02, 8.734e-02, -4.234e-02, 1.44e-02, -4.729e-03, 7.978e-04, 5.553e-06),
    9: (0.0, -1.045e-01, 1.025e-01, -5.588e-02, 1.173e-02, 4.08e-04, -8.987e-04, 1.671e-04),
    10: (0.0, -1.421e-01, 8.662e-02, -2.652e-02, 2.67e-03, 4.047e-04, -1.204e-04, 8.307e-06),
    11: (0.0, -6.433e-02, 3.887e-02, -7.524e-03, 7.355e-04, -1.131e-05, -6.455e-06, 6.216e-07),
    12: (0.0, 4.35e-03, -5.011e-03, 7.915e-04, -3.186e-05, -3.378e-06, 3.324e-07, -8.63e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209489B2/example-3")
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
