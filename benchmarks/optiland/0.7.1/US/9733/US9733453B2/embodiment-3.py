"""US9733453B2/embodiment-3: miniature camera lens, 6 elements, 4.74 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.74 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.956, 0.701, (1.544, 55.9)),  # 1
    (19.528, 0.045, None),
    (INF, 0.032, None),  # 3: stop
    (5.172, 0.24, (1.64, 23.3)),
    (2.397, 0.398, None),  # 5
    (30.67, 0.365, (1.544, 55.9)),
    (41.726, 0.235, None),
    (3.016, 0.315, (1.544, 55.9)),
    (3.889, 0.555, None),
    (-1.411, 0.393, (1.544, 55.9)),  # 10
    (-1.523, 0.05, None),
    (2.188, 1.142, (1.535, 55.7)),
    (1.834, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.625, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.086729, 1.6725e-03, 2.19e-03, -3.2743e-03, -1.5989e-03, 2.8519e-03, -1.7944e-03, 0.0),
    2: (3.0, -5.6043e-02, 5.337e-02, -3.1864e-02, 6.1535e-03, 2.5376e-04, -3.5538e-04, 0.0),
    4: (-15.49, -1.019e-01, 8.6736e-02, -2.0543e-02, -1.9651e-02, 2.382e-02, -7.2111e-03, 0.0),
    5: (-6.3207, -7.3839e-03, 1.4285e-02, 2.0993e-02, -2.5055e-02, 1.47e-02, 0.0, 0.0),
    6: (3.0, -7.8835e-03, -4.3196e-02, 3.241e-02, -5.2262e-02, 2.9588e-02, -2.7394e-04, 0.0),
    7: (3.0, -5.0116e-02, 4.3814e-04, -9.6348e-03, -4.5452e-03, 6.9418e-03, 0.0, 0.0),
    8: (-3.6054, -7.1792e-02, -9.5484e-03, -2.9556e-03, -1.8234e-03, 2.0584e-03, 2.1996e-03, -1.0954e-03),
    9: (-1.0, -2.1818e-02, -2.3499e-02, 5.2323e-03, 2.8101e-03, -8.3953e-04, -5.5393e-05, -6.4194e-06),
    10: (-8.2723, -1.99e-02, -3.6439e-04, 1.3355e-02, -4.7593e-03, 3.5695e-05, 1.1733e-04, 0.0),
    11: (-0.73546, 3.6913e-02, -1.6036e-02, 6.7622e-03, 1.2158e-03, -2.6598e-04, -1.3702e-04, 2.4006e-05),
    12: (-14.063, -7.0662e-02, 2.6141e-02, -1.121e-02, 3.7714e-03, -7.0303e-04, 6.6227e-05, -2.5166e-06),
    13: (-5.4606, -3.5878e-02, 9.8724e-03, -2.5913e-03, 4.5718e-04, -5.1376e-05, 3.3528e-06, -9.5884e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733453B2/embodiment-3")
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
