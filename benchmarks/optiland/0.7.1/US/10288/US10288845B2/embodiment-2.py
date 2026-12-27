"""US10288845B2/embodiment-2: camera lens, 5 elements, 10.02 mm, f/2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.02 / 2.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.597, 1.874, (1.545, 56)),  # 1
    (53.838, 0.05, None),
    (INF, 0.08, None),  # 3: stop
    (-3.926, 0.291, (1.634, 23.8)),
    (28.648, 0.11, None),  # 5
    (4.084, 0.481, (1.544, 56)),
    (6.276, 0.365, None),
    (48.175, 0.378, (1.544, 56)),
    (4.257, 0.401, None),
    (2.254, 0.509, (1.66, 20.4)),  # 10
    (3.139, 0.54, None),
    (INF, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.846, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.22387, -1.1844e-03, 8.965e-04, -9.9354e-04, 2.7945e-04, -4.32e-05, -3.2271e-06, 7.4228e-07),
    2: (-99.0, -5.5147e-02, 1.0353e-01, -8.4575e-02, 3.5312e-02, -8.0573e-03, 9.7954e-04, -5.34e-05),
    4: (-34.292, -2.2394e-02, 1.1436e-01, -8.3448e-02, 2.3983e-02, -3.1632e-04, -1.0612e-03, 1.4247e-04),
    5: (26.466, 1.4965e-01, -3.8202e-01, 7.6172e-01, -7.6231e-01, 4.0631e-01, -1.0981e-01, 1.1993e-02),
    6: (4.1079, 6.2194e-02, -4.3677e-01, 9.6167e-01, -1.0252e+00, 5.7965e-01, -1.6583e-01, 1.899e-02),
    7: (8.967, -5.2803e-02, 6.5043e-02, 1.6198e-01, -3.9344e-01, 3.2123e-01, -1.1418e-01, 1.4912e-02),
    8: (-81.833, -2.5325e-01, 7.1744e-01, -9.5997e-01, 6.8505e-01, -2.6653e-01, 5.2346e-02, -4.2258e-03),
    9: (-76.867, -1.9064e-01, 6.4713e-01, -9.5878e-01, 7.9449e-01, -3.7686e-01, 9.44e-02, -9.6228e-03),
    10: (-8.9795, -6.1526e-02, 1.8007e-01, -2.4061e-01, 1.8256e-01, -7.8712e-02, 1.7851e-02, -1.6526e-03),
    11: (-2.499, -6.8085e-02, 1.001e-01, -1.2215e-01, 9.2765e-02, -4.0429e-02, 9.2428e-03, -8.5972e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288845B2/embodiment-2")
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
