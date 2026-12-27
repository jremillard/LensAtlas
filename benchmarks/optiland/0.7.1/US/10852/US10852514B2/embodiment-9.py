"""US10852514B2/embodiment-9: miniature camera lens, 5 elements, 5.35 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 5.35 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.375, None),  # 1: stop
    (2.187, 1.268, (1.545, 56.1)),
    (-132.129, 0.038, None),
    (-200.0, 0.16, (1.65, 21.8)),
    (5.193, 0.241, None),  # 5
    (INF, 0.223, None),
    (179.599, 0.642, (1.566, 37.4)),
    (82.2, 0.487, None),
    (37.823, 0.969, (1.544, 56)),
    (-4.357, 1.425, None),  # 10
    (-3.892, 0.478, (1.544, 56)),
    (4.413, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.06, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.88617, -1.0744e-02, -3.64e-03, 1.5342e-03, -4.8276e-03, 3.0158e-03, -9.0588e-04, 0.0, 0.0, 0.0),
    3: (-99.0, -9.7891e-02, 3.1895e-01, -5.3777e-01, 4.604e-01, -1.9921e-01, 3.4076e-02, 0.0, 0.0, 0.0),
    4: (-99.0, -1.1371e-01, 4.2969e-01, -7.0923e-01, 6.0412e-01, -2.5866e-01, 4.3761e-02, 0.0, 0.0, 0.0),
    5: (1.9228, -4.076e-02, 1.9887e-01, -3.2892e-01, 3.1735e-01, -1.7808e-01, 5.6003e-02, -7.5534e-03, 0.0, 0.0),
    7: (23.691, -5.6848e-02, -9.6853e-03, 7.3164e-02, -1.354e-01, 1.2135e-01, -5.7692e-02, 1.1529e-02, 0.0, 0.0),
    8: (0.0, -6.3592e-02, 7.443e-03, 8.3518e-03, -1.6208e-02, 1.1373e-02, -4.1037e-03, 6.2252e-04, 0.0, 0.0),
    9: (-87.968, -3.3913e-02, -1.0704e-02, 3.4602e-03, -9.7821e-07, -5.0504e-04, -1.1257e-05, 1.458e-04, -5.3722e-05, 6.2618e-06),
    10: (-6.7331, -1.0404e-02, -7.4739e-03, 7.8861e-04, 1.6894e-03, -1.2008e-03, 4.3095e-04, -8.4089e-05, 8.3389e-06, -3.2991e-07),
    11: (-1.0644, -3.9534e-02, 5.1454e-03, 7.6578e-04, -1.9549e-04, 1.2289e-05, 3.7661e-07, -9.115e-08, 4.6831e-09, -8.46e-11),
    12: (-0.11219, -4.3393e-02, 8.6539e-03, -1.4314e-03, 1.7394e-04, -1.4692e-05, 7.751e-07, -2.1555e-08, 1.9864e-10, 1.4119e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852514B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
