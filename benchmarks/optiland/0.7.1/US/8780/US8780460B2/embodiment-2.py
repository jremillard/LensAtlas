"""US8780460B2/embodiment-2: miniature camera lens, 5 elements, 2.01 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.01 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.105, None),  # 1: stop
    (1.097, 0.336, (1.544, 55.9)),
    (1.853, 0.097, None),
    (1.247, 0.23, (1.64, 23.3)),
    (1.198, 0.181, None),  # 5
    (-5.922, 0.505, (1.544, 55.9)),
    (-0.47, 0.05, None),
    (-0.397, 0.23, (1.64, 23.3)),
    (-0.56, 0.035, None),
    (1.39, 0.3, (1.535, 55.7)),  # 10
    (0.539, 0.4, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.066312, -4.0346e-02, 4.3541e-01, -2.817e+00, 1.0046e+01, -2.057e+01, -1.4193e+00, 0.0),
    3: (-12.501, -6.3188e-01, 5.3753e-01, -3.676e+00, 2.2726e+00, -6.9744e+00, -1.0239e+01, 0.0),
    4: (-0.17941, -1.2762e+00, -1.1292e+00, -1.9135e+00, 6.0791e-01, -4.8083e-01, -1.7379e+01, -5.5416e+01),
    5: (-1.5925, -3.8821e-01, -1.6169e+00, 1.8022e+00, 1.2536e+01, -4.4644e+01, 3.137e+01, 0.0),
    6: (-30.0, -1.0237e-02, -1.2814e+00, 5.3858e+00, -5.3728e+00, -1.0121e+01, 3.826e+01, 0.0),
    7: (-2.0775, 1.8753e-01, -9.0888e-01, 2.5281e+00, -5.6207e+00, 6.2164e+00, 3.6163e+00, 1.9217e+01),
    8: (-2.2847, 7.2886e-01, -8.3712e-01, 4.2414e+00, -1.8083e+01, 3.6895e+01, -4.0157e+01, -4.1344e-01),
    9: (-3.717, -1.8633e-01, 2.0475e+00, -5.1993e+00, 8.773e+00, -8.4976e+00, 3.6688e+00, -6.8109e-01),
    10: (-1.0892, -1.5726e+00, 3.8721e+00, -7.8969e+00, 1.0992e+01, -8.9456e+00, 3.8481e+00, 0.0),
    11: (-4.8361, -6.3402e-01, 1.2213e+00, -1.958e+00, 2.0431e+00, -1.3226e+00, 4.827e-01, -7.4915e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780460B2/embodiment-2")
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
