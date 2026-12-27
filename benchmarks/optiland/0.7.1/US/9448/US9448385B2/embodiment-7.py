"""US9448385B2/embodiment-7: miniature camera lens, 6 elements, 4.1 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.1 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.312, None),  # 1: stop
    (1.476, 0.561, (1.544, 55.9)),
    (17.478, 0.05, None),
    (-44.461, 0.23, (1.614, 25.6)),
    (5.517, 0.484, None),  # 5
    (-29.812, 0.323, (1.608, 25.7)),
    (7.608, 0.219, None),
    (-2.764, 0.5, (1.544, 55.9)),
    (-1.457, 0.08, None),
    (3.431, 0.32, (1.64, 23.3)),  # 10
    (3.07, 0.674, None),
    (3.076, 0.38, (1.535, 55.7)),
    (1.35, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14786, -1.3679e-02, 7.1321e-02, -2.3298e-01, 3.1683e-01, -1.9389e-01, 0.0, 0.0),
    3: (-70.0, -6.6839e-02, -1.1315e-01, 6.4821e-01, -1.1093e+00, 8.044e-01, -2.3146e-01, 0.0),
    4: (-45.128, -6.2028e-02, -2.6503e-02, 7.581e-01, -1.5104e+00, 1.2893e+00, -3.814e-01, 0.0),
    5: (-3.9136, 3.5691e-03, 7.7382e-02, 1.8037e-01, -4.388e-01, 3.5743e-01, 7.8605e-04, 0.0),
    6: (20.0, -2.9785e-01, 4.8995e-01, -2.548e+00, 6.8306e+00, -1.0414e+01, 8.2898e+00, -2.6002e+00),
    7: (-1.0, -1.9066e-01, 2.3711e-01, -8.6882e-01, 1.6679e+00, -1.8386e+00, 1.0625e+00, -2.3565e-01),
    8: (-14.13, -7.1184e-03, 7.1999e-02, -1.0762e-01, 4.9373e-02, -5.9465e-03, 0.0, 0.0),
    9: (-1.1894, 1.9567e-02, -5.7436e-03, 5.0723e-03, 5.5165e-02, -5.5016e-02, 1.893e-02, -2.267e-03),
    10: (-8.8256, -1.0963e-01, 4.1872e-02, -3.2353e-02, 7.8294e-03, -5.4094e-04, 0.0, 0.0),
    11: (-35.301, -6.1061e-02, -3.7524e-03, 9.4533e-03, -1.0027e-02, 4.5615e-03, -8.733e-04, 5.8399e-05),
    12: (-59.648, -3.029e-01, 1.66e-01, -5.7537e-02, 1.5206e-02, -2.7784e-03, 2.9732e-04, -1.3907e-05),
    13: (-9.5775, -1.7194e-01, 9.3646e-02, -4.0783e-02, 1.258e-02, -2.4611e-03, 2.6681e-04, -1.2028e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448385B2/embodiment-7")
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
