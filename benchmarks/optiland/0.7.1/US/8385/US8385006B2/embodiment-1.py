"""US8385006B2/embodiment-1: miniature camera lens, 6 elements, 4.07 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.07 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.68817, 0.566, (1.544, 55.9)),  # 1
    (-54.4366, -0.026, None),
    (INF, 0.187, None),  # 3: stop
    (-3.3598, 0.261, (1.632, 23.4)),
    (-40.4367, 0.113, None),  # 5
    (2.27747, 0.266, (1.544, 55.9)),
    (2.325, 0.619, None),
    (-1.67621, 0.491, (1.53, 55.8)),
    (-1.33483, 0.057, None),
    (2.82225, 0.338, (1.53, 55.8)),  # 10
    (1.87605, 0.375, None),
    (1.30053, 0.464, (1.53, 55.8)),
    (1.09292, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.29, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.994728, 1.59061e-03, 1.09469e-02, -1.46547e-01, 3.00673e-01, -5.23152e-01, 4.09767e-01, -1.59312e-01),
    2: (-1.0, -7.66451e-02, -7.01206e-02, -5.69562e-02, 6.34619e-01, -1.07352e+00, -3.41685e-01, 1.15796e+00),
    4: (-10.0, 9.27752e-02, -3.41956e-02, 1.13669e-01, -3.41332e-01, 2.19885e-01, 2.09379e-01, -1.66569e-01),
    5: (-1.0, 1.87048e-01, -3.04114e-02, 2.87264e-02, -1.58393e-02, -1.04721e-01, 1.36113e-01, -1.46176e-02),
    6: (-1.0, -5.38455e-02, -3.44462e-02, -2.14017e-02, 3.57584e-03, 0.0, 0.0, 0.0),
    7: (-1.0, -2.83211e-02, -3.33608e-02, -1.31147e-02, 2.65328e-03, 0.0, 0.0, 0.0),
    8: (-3.61596, -1.06439e-01, 5.81821e-02, -1.07226e-01, 9.1527e-02, -1.17124e-03, -1.57509e-02, -4.87416e-03),
    9: (-1.2141, -4.12421e-02, 2.56195e-02, -3.19532e-02, 1.11242e-02, 8.02637e-03, 2.57108e-03, -2.59621e-03),
    10: (-5.67803, -2.86288e-02, 7.40712e-03, -3.90295e-03, 1.00887e-03, 2.13454e-05, -4.88672e-05, 4.7449e-06),
    11: (-10.0, -1.52934e-04, -7.81982e-03, 5.54585e-04, 2.1352e-04, -6.99915e-07, -1.21257e-05, 1.09951e-06),
    12: (-7.59004, -6.31902e-02, 7.22119e-03, -1.85957e-04, 0.0, 0.0, 0.0, 0.0),
    13: (-5.68534, -4.25796e-02, 2.01384e-03, -5.15087e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8385006B2/embodiment-1")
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
