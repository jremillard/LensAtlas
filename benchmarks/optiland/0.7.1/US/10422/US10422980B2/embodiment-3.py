"""US10422980B2/embodiment-3: miniature camera lens, 7 elements, 3.862 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.862 / 2.15
HALF_FIELD = 37.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.72, 0.24, (1.6355, 23.97)),
    (1.352, 0.06, None),
    (1.815, 0.47, (1.5352, 56.09)),
    (13.277, 0.07, None),  # 5
    (11.414, 0.325, (1.882, 37.22)),
    (-13.033, 0.306, None),
    (2.054, 0.283, (1.6509, 21.52)),
    (2.11, 1.117, None),
    (-4.071, 0.544, (1.5352, 56.09)),  # 10
    (-1.218, 0.03, None),
    (18.541, 0.642, (1.5346, 56.07)),
    (7.842, 0.075, None),
    (3.402, 0.3, (1.9229, 20.88)),
    (1.391, 0.446, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-16.462, -7.8062e-02, 2.441e-05, 3.0048e-02, -2.6393e-02, 1.3471e-03, 6.9993e-03, -2.0721e-03),
    3: (-5.0836, -6.3019e-02, -8.079e-03, 3.3326e-02, -2.0597e-03, -1.4397e-02, -5.3137e-03, 3.2684e-03),
    4: (0.2913, -1.338e-01, 5.8145e-02, -1.1274e-03, -8.5973e-03, 5.8804e-03, -3.9745e-03, -6.3707e-04),
    5: (-156.37, -7.4907e-02, 3.7292e-02, -2.8882e-03, 5.5825e-03, -7.044e-03, 1.2314e-03, 1.9377e-03),
    6: (50.821, -3.0066e-02, 1e-02, 3.6908e-03, -4.8563e-03, -5.3576e-03, -1.2048e-03, 8.9456e-04),
    7: (0.0, -2.6821e-02, 3.0291e-02, -9.6934e-03, -1.123e-03, -1.0794e-03, -1.6521e-03, -5.4914e-05),
    8: (0.21329, -1.1995e-01, 3.1743e-02, -1.0219e-02, 7.1402e-03, -2.5207e-03, 1.9506e-04, -5.5758e-04),
    9: (0.19997, -8.8557e-02, 2.2619e-03, 1.5538e-03, 2.7878e-03, -2.8069e-04, -8.6132e-04, -1.2717e-04),
    10: (5.2579, 1.5553e-02, 1.8881e-02, -5.8993e-03, -3.7111e-04, 9.7046e-05, 8.1744e-05, -1.0508e-05),
    11: (-3.5454, -3.4649e-02, 3.3674e-02, -4.376e-03, -6.4904e-04, 2.4946e-05, 6.534e-06, 1.1638e-05),
    12: (59.99, -1.7766e-02, 2.4309e-03, 1.827e-04, 2.0225e-05, -2.9371e-05, 4.1639e-06, -2.1274e-07),
    13: (5.0969, -1.1207e-02, -3.4924e-03, 4.5852e-05, -2.0641e-05, 4.0731e-06, -8.554e-07, 6.8646e-08),
    14: (-12.568, -3.1605e-02, -7.0748e-04, 2.6584e-04, -3.8795e-06, -4.5296e-06, -1.8835e-07, 6.0136e-08),
    15: (-5.4097, -3.8783e-02, 5.4629e-03, -3.6748e-04, -2.47e-06, 1.0737e-06, 5.5312e-08, -1.146e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10422980B2/embodiment-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
