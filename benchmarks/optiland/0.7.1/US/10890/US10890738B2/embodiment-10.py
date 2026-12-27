"""US10890738B2/embodiment-10: miniature camera lens, 5 elements, 5.54 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.54 / 2.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.509, None),  # 1: stop
    (1.4, 0.722, (1.545, 56)),
    (19.458, 0.047, None),
    (-8.912, 0.201, (1.7, 16.9)),
    (-21.157, 0.433, None),  # 5
    (INF, 0.08, None),
    (-2.596, 0.209, (1.624, 24)),
    (-52.833, 1.216, None),
    (-11.011, 0.507, (1.7, 16.9)),
    (-4.261, 0.252, None),  # 10
    (-3.402, 0.28, (1.544, 55.9)),
    (INF, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.496, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.028533, -1.3452e-02, 5.8515e-02, -1.8817e-01, 3.2231e-01, -3.3433e-01, 1.8344e-01, -4.4991e-02, 0.0),
    3: (0.0, 1.4701e-02, 1.1845e-01, -2.1596e-01, 1.1389e-01, -1.2483e-02, -7.6665e-03, 0.0, 0.0),
    4: (0.0, 1.054e-01, 9.6173e-02, -1.1322e-01, 4.2194e-02, 2.0719e-02, -1.8114e-02, 0.0, 0.0),
    5: (70.094, 1.3946e-01, -2.4673e-02, 3.1272e-01, -6.1927e-01, 6.9136e-01, -3.3537e-01, 0.0, 0.0),
    7: (-52.371, 4.5847e-02, 4.144e-01, -1.1723e+00, 1.3513e+00, -7.1944e-01, 0.0, 0.0, 0.0),
    8: (0.0, 4.3007e-01, -4.6136e-01, 9.6536e-01, -1.7962e+00, 1.8333e+00, -7.7396e-01, 0.0, 0.0),
    9: (12.243, -5.0048e-03, -8.0417e-03, -4.1688e-02, 5.3185e-02, -4.1445e-02, 1.8059e-02, -2.957e-03, 0.0),
    10: (0.54895, 1.0376e-02, -4.1143e-02, 2.6667e-02, -7.8649e-03, -3.9657e-03, 3.0239e-03, -4.6724e-04, 0.0),
    11: (-1.0, -8.3523e-02, -5.1447e-02, 1.6868e-01, -1.3147e-01, 5.1447e-02, -1.096e-02, 1.1812e-03, -4.6891e-05),
    12: (0.0, -1.1352e-01, 9.2508e-03, 6.2948e-02, -6.0246e-02, 2.899e-02, -8.1815e-03, 1.2681e-03, -8.2815e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10890738B2/embodiment-10")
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
