"""US8488259B2/embodiment-11: miniature camera lens, 5 elements, 4.04 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.04 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.32749, 0.621, (1.544, 55.9)),  # 1
    (29.1955, -0.001, None),
    (INF, 0.07, None),  # 3: stop
    (-19.2108, 0.285, (1.64, 23.3)),
    (4.0974, 0.185, None),  # 5
    (INF, 0.323, None),
    (-6.8302, 0.277, (1.634, 23.8)),
    (-11.1884, -0.21, None),
    (INF, 0.489, None),
    (-2.67555, 0.796, (1.544, 55.9)),  # 10
    (-0.73298, -0.765, None),
    (INF, 0.976, None),
    (-1.78977, 0.28, (1.535, 56.3)),
    (1.49657, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.75808, 2.50361e-01, -1.82248e-01, 1.83046e-01, -1.6732e-01, 1.28441e-01, -1.02866e-01),
    2: (90.0, -6.00547e-02, 4.095e-02, -2.70433e-03, -8.7815e-02, -9.44558e-03, 3.87203e-02),
    4: (90.0, -3.91269e-03, 6.82929e-02, 2.50409e-01, -7.88943e-01, 9.37709e-01, -3.74415e-01),
    5: (18.6702, 3.98079e-02, 6.18629e-02, 2.55389e-01, -7.80353e-01, 1.11077e+00, -3.87561e-01),
    7: (3.09776, -2.20484e-01, -1.88174e-01, 4.71614e-01, -6.0319e-01, 3.38448e-01, 0.0),
    8: (90.0, -2.0159e-01, -1.63384e-02, 1.05237e-01, -1.87915e-02, -5.3052e-04, 0.0),
    10: (2.47057, -1.37556e-01, 1.4491e-01, -1.77657e-01, 2.39863e-01, -1.46287e-01, 2.54477e-02),
    11: (-3.29279, -1.58646e-01, 1.42412e-01, -1.01504e-01, 5.38791e-02, -1.57887e-02, 1.24102e-03),
    13: (-14.5368, -2.04697e-03, -2.53166e-02, 9.69243e-03, -6.7811e-04, -1.37559e-04, 1.72861e-05),
    14: (-18.2726, -5.82042e-02, 1.43146e-02, -5.03165e-03, 1.21604e-03, -1.7702e-04, 1.17686e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8488259B2/embodiment-11")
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
