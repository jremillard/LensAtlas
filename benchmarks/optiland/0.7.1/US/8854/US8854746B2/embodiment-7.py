"""US8854746B2/embodiment-7: miniature camera lens, 5 elements, 3.81 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.228, None),  # 1: stop
    (1.544, 0.568, (1.544, 55.9)),
    (5.463, 0.35, None),
    (-3.063, 0.24, (1.634, 23.8)),
    (-100.0, 0.041, None),  # 5
    (INF, 0.08, None),
    (3.036, 0.59, (1.544, 55.9)),
    (-5.182, 0.346, None),
    (-0.878, 0.445, (1.634, 23.8)),
    (-1.134, 0.05, None),  # 10
    (1.953, 0.751, (1.634, 23.8)),
    (1.501, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.87, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.9282, 1.3527e-01, -5.725e-02, 8.6064e-02, -1.9452e-01, 2.4712e-01, -1.4672e-01, 0.0),
    3: (-1.0, -3.4006e-02, -3.401e-02, -1.9376e-02, 3.178e-02, -1.5873e-01, 9.3581e-02, 0.0),
    4: (2.683, -1.4691e-01, 2.5137e-01, -2.4743e-01, 3.6086e-01, -5.0342e-01, 2.8811e-01, 0.0),
    5: (20.0, -3.3391e-01, 5.9594e-01, -5.5588e-01, 5.5907e-01, -4.4146e-01, 1.9053e-01, 0.0),
    7: (-39.77, -1.3237e-01, -3.2488e-02, 1.3786e-01, -1.5922e-01, 8.6774e-03, 0.0, 0.0),
    8: (16.132, 2.1204e-02, -2.1503e-01, 1.5835e-01, -5.739e-02, 3.1625e-03, 0.0, 0.0),
    9: (-4.3925, -1.2459e-01, -1.8947e-01, 1.7594e-01, 9.437e-02, -1.0733e-01, 2.0486e-02, -2.63e-05),
    10: (-6.4166, -4.1211e-01, 4.7048e-01, -4.9709e-01, 3.781e-01, -1.4296e-01, 1.9974e-02, 0.0),
    11: (-4.6622, -3.5262e-01, 2.334e-01, -1.2218e-01, 3.5698e-02, -5.7084e-03, 5.6094e-04, -4.3115e-06),
    12: (-5.8871, -1.3814e-01, 7.1013e-02, -3.0015e-02, 8.102e-03, -1.337e-03, 1.199e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8854746B2/embodiment-7")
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
