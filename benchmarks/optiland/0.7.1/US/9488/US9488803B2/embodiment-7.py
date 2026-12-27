"""US9488803B2/embodiment-7: miniature camera lens, 6 elements, 3.01 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.01 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (3.289, 0.366, (1.544, 55.9)),
    (-22.202, 0.06, None),
    (5.626, 0.307, (1.65, 21.4)),
    (7.702, 0.224, None),  # 5
    (-9.496, 0.646, (1.544, 55.9)),
    (-1.86, 0.183, None),
    (-0.859, 0.318, (1.65, 21.4)),
    (-1.66, 0.05, None),
    (8.398, 0.932, (1.535, 56.3)),  # 10
    (-0.802, 0.05, None),
    (4.282, 0.394, (1.544, 55.9)),
    (0.637, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.367, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.8914, -2.1717e-02, 3.7776e-01, -1.2572e+00, 1.2828e+00, 2.0285e+00, -3.6199e+00),
    3: (-18.951, -1.4581e-01, 2.2475e-01, 5.1629e-01, -1.5021e+00, 6.6943e-01, -3.4243e-01),
    4: (-18.109, -3.4042e-01, 6.0346e-01, -1.1028e+00, 1.0447e+00, 1.45e-02, -1.9141e+00),
    5: (-30.257, -2.873e-01, 1.4689e-01, -1.5281e-01, 1.7001e-01, -2.7007e-01, 1.1109e-01),
    6: (-1.0, -1.4487e-01, -4.1175e-02, 1.6282e-01, -1.4313e-01, -1.1288e-01, 1.2614e-01),
    7: (0.41904, -4.0908e-02, -1.7739e-01, 5.5016e-02, 1.0562e-02, 6.3826e-03, -2.8492e-03),
    8: (-1.1923, 3.114e-01, -8.9666e-01, 1.138e+00, -9.237e-01, 5.9689e-01, -1.8309e-01),
    9: (-1.8478, 1.3811e-01, -2.6923e-01, 3.2722e-01, -2.4821e-01, 1.2839e-01, -2.8692e-02),
    10: (-0.71831, -1.6735e-01, 1.517e-01, -9.8712e-02, 1.4072e-02, 2.5468e-03, 8.3197e-04),
    11: (-4.6056, -6.251e-02, -3.3239e-02, 1.0486e-01, -8.3534e-02, 2.6443e-02, -2.7349e-03),
    12: (-1.0, -1.538e-01, 4.1056e-02, -6.7412e-03, 5.7624e-04, 1.0584e-04, -3.1632e-05),
    13: (-4.1802, -7.1268e-02, 2.2822e-02, -5.9391e-03, 1.0578e-03, -1.3056e-04, 8.0021e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488803B2/embodiment-7")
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
