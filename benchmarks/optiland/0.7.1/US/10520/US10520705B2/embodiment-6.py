"""US10520705B2/embodiment-6: miniature camera lens, 6 elements, 4.76 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.76 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.565, None),  # 1: stop
    (1.665, 0.823, (1.545, 56.1)),
    (5.611, 0.107, None),
    (7.704, 0.245, (1.671, 19.3)),
    (3.464, 0.317, None),  # 5
    (8.048, 0.322, (1.584, 28.2)),
    (8.51, 0.29, None),
    (4.942, 0.3, (1.614, 26)),
    (5.099, 0.449, None),
    (17.387, 0.615, (1.544, 56)),  # 10
    (-1.746, 0.23, None),
    (-4.297, 0.428, (1.534, 55.9)),
    (1.771, 0.0, None),
    (INF, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.581, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.077859, 2.0814e-03, -9.1913e-03, 3.1694e-02, -4.4165e-02, 2.8319e-02, -7.4865e-03, 0.0, 0.0, 0.0),
    3: (11.939, -1.1127e-01, 9.9045e-02, -6.0356e-02, 1.7046e-02, -2.3061e-03, -4.5917e-04, 0.0, 0.0, 0.0),
    4: (18.463, -1.8948e-01, 3.1406e-01, -2.7902e-01, 1.6793e-01, -6.2044e-02, 1.1639e-02, 0.0, 0.0, 0.0),
    5: (3.8762, -1.2557e-01, 2.5992e-01, -1.9375e-01, 7.2899e-02, 2.744e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-90.988, -1.0213e-01, 7.6166e-02, -9.6712e-02, 1.9961e-02, 3.209e-02, -2.433e-02, 0.0, 0.0, 0.0),
    7: (30.276, -1.3361e-01, 4.4085e-02, 1.1786e-01, -4.1392e-01, 4.9571e-01, -2.875e-01, 6.6022e-02, 0.0, 0.0),
    8: (-2.3713, -1.9413e-01, 8.6382e-02, 3.7774e-02, -1.4784e-01, 1.4279e-01, -6.613e-02, 1.1765e-02, 0.0, 0.0),
    9: (-8.6845, -1.7879e-01, 9.0716e-02, -5.6342e-02, 3.3122e-02, -1.0556e-02, 1.5827e-03, -9.1899e-05, 0.0, 0.0),
    10: (37.204, 1.1364e-02, -8.0974e-02, 6.5965e-02, -4.5381e-02, 2.0965e-02, -5.609e-03, 8.4164e-04, -6.5839e-05, 2.0786e-06),
    11: (-5.9961, 3.843e-02, -7.8403e-02, 6.7412e-02, -3.5253e-02, 1.2307e-02, -2.8181e-03, 3.9746e-04, -3.0867e-05, 1.0016e-06),
    12: (-3.4531, -1.667e-01, 8.1519e-02, -1.1922e-02, -1.266e-03, 7.3252e-04, -1.1887e-04, 9.887e-06, -4.2681e-07, 7.5659e-09),
    13: (-12.25, -1.167e-01, 6.8884e-02, -2.8697e-02, 8.0923e-03, -1.5569e-03, 1.9811e-04, -1.564e-05, 6.864e-07, -1.2739e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-6")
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
