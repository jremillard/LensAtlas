"""US10365460B2/embodiment-6: miniature camera lens, 7 elements, 4.25 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.25 / 1.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.514, 0.569, (1.544, 56)),  # 1
    (-26.327, 0.05, None),
    (3.176, 0.397, (1.544, 56)),
    (7.958, 0.006, None),
    (INF, 0.044, None),  # 5: stop
    (9.674, 0.24, (1.639, 23.5)),
    (3.009, 0.32, None),
    (7.852, 0.646, (1.544, 56)),
    (-4.234, 0.533, None),
    (-2.272, 0.353, (1.544, 56)),  # 10
    (-1.906, 0.05, None),
    (3905.428, 0.734, (1.607, 26.6)),
    (9.091, 0.529, None),
    (6.752, 0.453, (1.534, 55.9)),
    (1.844, 0.64, None),  # 15
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.025, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.8854, -2.1748e-02, 1.073e-02, -1.4245e-02, 1.2714e-02, -5.7902e-03, 1.2872e-03, -1.0895e-04),
    2: (90.0, -1.0933e-01, 1.6978e-01, -1.6436e-01, 1.0465e-01, -4.0946e-02, 8.8021e-03, -7.8174e-04),
    3: (-7.6094, -1.0318e-01, 2.2051e-01, -3.4378e-01, 3.3541e-01, -2.0591e-01, 7.0741e-02, -1.0159e-02),
    4: (-0.78564, 8.3929e-02, -4.5473e-01, 6.9575e-01, -6.1573e-01, 3.2188e-01, -9.0247e-02, 1.0196e-02),
    6: (-87.982, 6.3915e-02, -4.3891e-01, 9.3956e-01, -1.0433e+00, 6.5633e-01, -2.1813e-01, 2.8908e-02),
    7: (-17.648, -8.0803e-03, -1.0559e-01, 3.5414e-01, -4.4742e-01, 2.9474e-01, -9.864e-02, 1.2777e-02),
    8: (-81.962, -7.7111e-02, 1.0022e-01, -1.7982e-01, 2.2472e-01, -1.5047e-01, 5.2999e-02, -7.7048e-03),
    9: (0.18803, 3.2031e-03, -1.2474e-01, 2.1473e-01, -1.8615e-01, 9.1298e-02, -2.5508e-02, 3.3129e-03),
    10: (1.4515, 1.0418e-02, 6.2512e-02, 5.0721e-02, -1.2173e-01, 9.6527e-02, -3.7559e-02, 5.4983e-03),
    11: (-9.841, -2.6367e-01, 5.8779e-01, -7.7687e-01, 6.3038e-01, -2.9215e-01, 6.9135e-02, -6.4876e-03),
    12: (-30.608, -1.907e-02, -2.2474e-02, 1.9164e-02, -3.8989e-02, 3.2939e-02, -1.1657e-02, 1.3543e-03),
    13: (-89.576, 9.7011e-03, -2.6203e-02, 4.0485e-03, 2.503e-03, -1.3523e-03, 2.6076e-04, -1.823e-05),
    14: (-2.0862, -1.5706e-01, 8.2825e-02, -4.8481e-02, 1.6019e-02, -2.5778e-03, 1.9134e-04, -5.1446e-06),
    15: (-2.8609, -1.3931e-01, 7.3726e-02, -2.7415e-02, 5.869e-03, -7.0862e-04, 4.5283e-05, -1.2e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10365460B2/embodiment-6")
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
