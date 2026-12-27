"""US11487089B2/embodiment-6: miniature camera lens, 5 elements, 3.04 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.04 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.233, None),  # 1: stop
    (1.038, 0.401, (1.545, 56.1)),
    (3.22, 0.066, None),
    (100.0, 0.18, (1.669, 19.5)),
    (5.919, 0.108, None),  # 5
    (INF, 0.111, None),
    (13.956, 0.198, (1.669, 19.5)),
    (7.924, 0.402, None),
    (-5.33, 0.419, (1.566, 37.4)),
    (-1.113, 0.356, None),  # 10
    (-3.952, 0.31, (1.544, 56)),
    (1.496, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -3.4133e-02, 3.2639e-01, -2.1061e+00, 5.6042e+00, -7.5878e+00, 1.9698e+00, 0.0, 0.0, 0.0),
    3: (0.0, -3.301e-01, 8.5851e-01, -5.8694e+00, 2.7926e+01, -6.0764e+01, 4.5632e+01, 0.0, 0.0, 0.0),
    4: (0.0, -3.1891e-01, 1.9333e+00, -6.6931e+00, 2.8595e+01, -6.2409e+01, 4.9167e+01, 0.0, 0.0, 0.0),
    5: (0.0, -9.9027e-02, 8.4525e-01, 4.6414e+00, -2.8016e+01, 7.4522e+01, -7.7582e+01, 0.0, 0.0, 0.0),
    7: (0.0, -6.7412e-01, 1.5178e+00, -2.1943e+01, 1.829e+02, -8.4647e+02, 2.2029e+03, -2.968e+03, 1.5633e+03, 0.0),
    8: (0.0, -3.831e-01, -8.675e-01, 7.1132e+00, -3.1762e+01, 9.3131e+01, -1.7054e+02, 1.908e+02, -1.1843e+02, 3.0367e+01),
    9: (0.0, 1.247e-01, 4.3299e-02, -1.0571e+00, 2.5395e+00, -3.3381e+00, 2.5907e+00, -1.16e+00, 2.7677e-01, -2.7309e-02),
    10: (-1.0, 3.8884e-01, -3.2087e-01, 1.2908e-01, 2.5515e-01, -4.9571e-01, 3.7752e-01, -1.5067e-01, 3.1201e-02, -2.6468e-03),
    11: (0.0, 5.5751e-03, -4.3924e-01, 6.8833e-01, -4.8606e-01, 1.9633e-01, -4.8203e-02, 7.101e-03, -5.7302e-04, 1.9155e-05),
    12: (-1.0, -3.9306e-01, 2.8292e-01, -1.8664e-01, 1.0328e-01, -4.3965e-02, 1.3151e-02, -2.5454e-03, 2.8287e-04, -1.3569e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487089B2/embodiment-6")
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
