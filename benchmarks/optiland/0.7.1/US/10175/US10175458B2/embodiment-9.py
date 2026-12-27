"""US10175458B2/embodiment-9: miniature camera lens, 5 elements, 8.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.6 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.588, None),  # 1: stop
    (2.173, 0.927, (1.545, 56.1)),
    (-18.361, 0.2, None),
    (-3.388, 0.35, (1.639, 23.3)),
    (2.378, 0.163, None),  # 5
    (1.853, 0.795, (1.66, 20.4)),
    (40.696, 0.243, None),
    (-1.831, 0.389, (1.66, 20.4)),
    (-2.999, 0.247, None),
    (3.355, 0.45, (1.544, 56)),  # 10
    (3.645, 4.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.11391, -9.2218e-03, 7.316e-03, -6.3045e-03, 2.2396e-03, -3.8429e-04, 0.0),
    3: (-90.0, 3.3812e-02, 5.4551e-02, -1.0866e-01, 7.5085e-02, -2.411e-02, 2.9944e-03),
    4: (0.54254, 2.1019e-01, -1.5229e-01, 3.6706e-02, 1.8877e-02, -1.3318e-02, 2.2539e-03),
    5: (-0.69401, 7.8241e-02, -8.8424e-02, 2.5318e-02, 1.1983e-02, -5.8691e-03, 9.7001e-05),
    6: (-0.19563, -1.1439e-01, 4.3733e-02, -7.645e-04, -3.3624e-02, 2.7842e-02, -6.3927e-03),
    7: (86.918, -6.1835e-02, -2.1966e-02, 1.2908e-01, -1.5821e-01, 8.4547e-02, -1.6403e-02),
    8: (-0.63684, 1.7764e-01, -6.2465e-02, 6.9917e-02, -1.0146e-01, 6.3968e-02, -1.4556e-02),
    9: (0.25779, 1.2385e-01, 6.8054e-02, -1.3705e-01, 1.0545e-01, -4.371e-02, 8.1961e-03),
    10: (-34.17, -8.9311e-02, 1.2593e-02, -4.3051e-02, 5.5447e-02, -3.3319e-02, 7.5188e-03),
    11: (-49.565, -4.3846e-02, -5.7253e-02, 6.8887e-02, -4.3583e-02, 1.4165e-02, -1.9437e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175458B2/embodiment-9")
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
