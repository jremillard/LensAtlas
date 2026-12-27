"""US10247918B1/embodiment-2: miniature camera lens, 7 elements, 3.878 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.878 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.075, None),  # 1: stop
    (155.27, 0.22, (1.6613, 20.37)),
    (14.106, 0.025, None),
    (2.067, 0.506, (1.5352, 56.09)),
    (-22.809, 0.504, None),  # 5
    (23.793, 0.21, (1.8211, 24.06)),
    (6.409, 0.09, None),
    (-17.022, 0.316, (1.6509, 21.52)),
    (-9.748, 0.55, None),
    (-1.865, 0.615, (1.5352, 56.09)),  # 10
    (-0.989, 0.03, None),
    (5.898, 0.74, (1.5352, 56.09)),
    (4.129, 0.05, None),
    (2.816, 0.32, (1.6713, 19.24)),
    (1.161, 0.618, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.1129e-03, -2.943e-03, 6.9524e-03, -4.8218e-02, 3.1776e-02, 0.0, 0.0),
    3: (0.0, 4.1941e-02, -5.0495e-02, 1.2254e-02, -3.2655e-02, 2.3802e-02, 0.0, 0.0),
    4: (0.68853, 3.1604e-02, -7.7962e-02, 6.658e-02, -5.5053e-02, 9.3684e-03, 0.0, 0.0),
    5: (0.0, -5.3185e-02, 2.265e-02, -1.1016e-02, 6.2819e-03, -1.4475e-02, 0.0, 0.0),
    6: (0.0, -1.0275e-01, -4.3659e-02, 4.7257e-02, -6.5952e-03, 1.3106e-03, 0.0, 0.0),
    7: (0.0, -3.9406e-02, -1.0683e-02, 1.9052e-02, -5.3771e-03, -9.8593e-03, 0.0, 0.0),
    8: (83.779, -2.3308e-02, 5.1196e-02, -1.397e-03, -2.2686e-02, 4.9354e-03, 7.3236e-03, -5.2081e-03),
    9: (51.065, -6.0847e-02, 3.272e-02, -1.0082e-02, 1.1597e-02, 2.7287e-03, 3.009e-04, 3.3068e-05),
    10: (-0.22342, 2.026e-02, 1.2562e-02, -7.0132e-04, -1.2325e-03, -2.4344e-04, 1.3091e-04, -2.2027e-04),
    11: (-2.7085, -6.5072e-02, 4.0453e-02, -3.9483e-03, -4.0886e-04, -2.0207e-04, -4.0022e-05, 5.8778e-06),
    12: (-3.2593, -7.3569e-03, -1.7024e-03, -1.9501e-04, -5.6768e-06, -1.2279e-06, 2.4594e-06, -6.5587e-08),
    13: (-1.2967, -1.5017e-02, -2.1992e-03, 1.0112e-04, -8.6327e-05, 6.642e-06, 1.5879e-06, -1.3625e-07),
    14: (-3.4858, -4.0556e-02, 3.6184e-03, -2.5545e-04, 1.7174e-05, 3.1855e-06, -1.2852e-07, -5.567e-08),
    15: (-5.1929, -2.6323e-02, 3.2001e-03, -3.5207e-05, -1.7138e-05, 1.2965e-07, 5.0527e-08, -3.9472e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247918B1/embodiment-2")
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
