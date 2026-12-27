"""US8743478B2/table-16: miniature camera lens, 5 elements, 4.45 mm, f/3.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.45 / 3.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.63865, 0.573, (1.544, 55.9)),  # 1
    (-27.46936, 0.07, None),
    (INF, 0.071, None),  # 3: stop
    (10.089853, 0.414, (1.634, 23.8)),
    (1.911857, 0.209, None),  # 5
    (-14.310631, 0.718, (1.535, 56.3)),
    (-3.395472, 0.313, None),
    (10.989011, 0.404, (1.607, 26.6)),
    (-90.09009, 0.571, None),
    (17.111567, 0.707, (1.544, 55.9)),  # 10
    (2.10489, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.366023, -4.85078e-03, 7.11596e-03, -2.21036e-02, 3.65925e-02, -2.38189e-02, 0.0, 0.0),
    2: (-19.9951, -1.45884e-02, 3.11616e-02, 2.27265e-02, -1.18546e-01, 8.90471e-02, 0.0, 0.0),
    4: (63.2623, -1.20935e-01, 1.28812e-01, -2.13314e-01, 3.89854e-01, -3.85898e-01, 0.0, 0.0),
    5: (1.09364, -1.37739e-01, 6.72334e-02, -2.80833e-02, -2.97941e-02, 2.62832e-01, 0.0, 0.0),
    6: (-20.0, -8.8016e-02, -1.82389e-01, 5.65492e-01, -1.27337e+00, 1.45486e+00, 0.0, 0.0),
    7: (-4.23008, -1.09047e-01, -3.47073e-02, 5.54561e-02, -2.70381e-03, 1.01805e-02, 0.0, 0.0),
    8: (-19.9999, -4.69959e-02, -5.09155e-02, 8.4553e-02, -1.65643e-02, -1.12117e-02, 3.44416e-03, 0.0),
    9: (20.0, -3.52395e-02, -2.80445e-02, 7.72181e-02, -4.37089e-02, 1.2148e-02, -1.77911e-03, 0.0),
    10: (1.65493, -2.34936e-01, 3.97669e-02, 2.05252e-02, -3.36388e-03, -4.20622e-03, -7.56833e-04, 6.98503e-04),
    11: (-8.32051, -1.13465e-01, 3.53511e-02, -7.80932e-03, 6.5944e-04, 3.74149e-05, -2.24339e-05, 1.97035e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743478B2/table-16")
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
