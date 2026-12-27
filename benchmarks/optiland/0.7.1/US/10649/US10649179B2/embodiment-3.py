"""US10649179B2/embodiment-3: wide-angle lens, 6 elements, 1.97 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.97 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.726, 0.295, (1.545, 56.1)),  # 1
    (3.046, 0.361, None),
    (INF, -0.088, None),
    (1.124, 0.302, (1.614, 26)),
    (1.129, 0.201, None),  # 5
    (INF, 0.023, None),  # 6: stop
    (7.657, 0.427, (1.545, 56.1)),
    (-2.228, -0.008, None),
    (INF, 0.103, None),
    (1.65, 0.568, (1.545, 56)),  # 10
    (-1.279, 0.136, None),
    (-0.69, 0.27, (1.614, 26)),
    (-2.164, 0.239, None),
    (1.46, 1.055, (1.544, 56)),
    (1.671, 0.45, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 3.5786e-01, -4.0367e-01, 3.4974e-01, -1.9091e-01, 5.8562e-02, -7.48e-03, 0.0),
    2: (-90.0, 1.2858e+00, -2.6e+00, 4.7854e+00, -4.909e+00, 2.4832e+00, -4.4657e-01, 0.0),
    4: (0.0, -1.2019e-01, -1.0938e+00, 3.6371e+00, -8.7633e+00, 9.3878e+00, -3.4178e+00, 0.0),
    5: (-2.5875, 1.9885e-01, -1.9634e+00, 1.5224e+01, -5.3234e+01, 7.8496e+01, 0.0, 0.0),
    7: (-1.0227, -2.2916e-01, -1.2909e+00, 7.0205e+00, -2.4884e+01, 2.2674e+01, 0.0, 0.0),
    8: (0.87838, -1.4798e+00, 4.5768e+00, -1.4535e+01, 2.7036e+01, -2.6646e+01, 0.0, 0.0),
    10: (-28.218, -4.8061e-01, 1.0739e+00, -1.1511e+00, 1.2282e+00, -7.5361e-01, -1.2008e+00, 0.0),
    11: (-12.738, -8.4587e-01, 4.702e-01, 5.4402e+00, -2.0446e+01, 2.9481e+01, -1.6204e+01, 0.0),
    12: (-2.0878, 9.4784e-02, 4.5012e-01, 1.8353e+00, -1.3588e+01, 2.1554e+01, -1.1022e+01, 0.0),
    13: (-3.3094, -5.5563e-02, 2.157e+00, -5.4097e+00, 6.3799e+00, -4.0511e+00, 1.3505e+00, -1.8605e-01),
    14: (-18.452, -1.3996e-01, 5.3708e-02, 4.6715e-02, -8.2739e-02, 4.5319e-02, -1.0774e-02, 8.602e-04),
    15: (-7.4936, -8.6749e-02, 5.3038e-02, -3.8087e-02, 1.9653e-02, -6.5157e-03, 1.1875e-03, -9.0911e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10649179B2/embodiment-3")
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
