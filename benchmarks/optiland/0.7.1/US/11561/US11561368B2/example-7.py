"""US11561368B2/example-7: miniature camera lens, 9 elements, 5.75 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.75 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.341, 0.446, (1.5443, 55.9)),  # 1: stop
    (2.282, 0.068, None),
    (2.38, 0.624, (1.5443, 55.9)),
    (26.896, 0.03, None),
    (5.75, 0.25, (1.6707, 19.2)),  # 5
    (3.036, 0.438, None),
    (18.522, 0.424, (1.5443, 55.9)),
    (16098.015, 0.213, None),
    (53.061, 0.363, (1.5443, 55.9)),
    (13.662, 0.061, None),  # 10
    (32.899, 0.462, (1.5443, 55.9)),
    (88.569, 0.322, None),
    (-26.385, 0.387, (1.5443, 55.9)),
    (-3.81, 0.03, None),
    (5.585, 0.45, (1.6707, 19.2)),  # 15
    (5.889, 0.639, None),
    (-37.413, 0.815, (1.5443, 55.9)),
    (3.035, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.53, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.9002, -7.186e-04, 5.579e-03, -7.302e-03, 6.063e-03, -3.156e-03, 7.983e-04, -8.423e-05),
    2: (-2.011, -2.984e-02, -5.625e-03, 5.549e-05, 1.178e-03, -4.964e-04, 5.493e-04, -1.576e-04),
    3: (-0.04061, -4.196e-02, -9.208e-03, 9.455e-04, 3.935e-04, 1.358e-03, -2.571e-04, -2.195e-05),
    4: (0.0, 3.431e-03, -8.054e-03, 7.458e-04, 3.387e-03, -1.726e-03, 2.08e-04, 8.709e-05),
    5: (-17.19, 1.448e-03, 5.594e-03, -6.388e-03, 5.631e-03, -3.885e-03, 1.551e-03, -2.278e-04),
    6: (-2.141, -2.521e-03, 1.295e-02, -4.539e-03, -1.851e-04, 7.817e-04, 2.125e-04, -1.201e-04),
    7: (152.3, -2.011e-02, -8.906e-03, 5.635e-03, -2.662e-03, -8.403e-04, 1.278e-03, -2.454e-04),
    8: (0.0, -3.349e-02, -7.41e-03, 1.663e-03, -1.447e-03, 6.238e-04, 4.046e-05, -5.658e-06),
    9: (0.0, -3.137e-02, -2.331e-02, 1.29e-02, -4.126e-03, -1.483e-03, 1.392e-03, -2.991e-04),
    10: (0.0, -4.353e-02, -1.566e-02, 3.283e-03, -6.584e-04, 4.252e-04, -1.18e-04, 3.441e-06),
    11: (0.0, -6.653e-02, 3.164e-03, -8.727e-04, 1.661e-03, -3.951e-04, 7.643e-05, -1.002e-05),
    12: (0.0, -5.095e-02, -1.235e-02, 1.77e-02, -7.617e-03, 1.812e-03, -2.375e-04, 1.427e-05),
    13: (0.0, 3.261e-02, -2.289e-02, 7.091e-03, -2.207e-03, 4.948e-04, -7.086e-05, 4.057e-06),
    14: (-9.875, 3.92e-02, -1.346e-02, -5.183e-04, 9.468e-04, -1.912e-04, 1.592e-05, -5.163e-07),
    15: (0.0, 3.482e-03, -2.31e-02, 8.253e-03, -1.756e-03, 2.509e-04, -2.158e-05, 7.588e-07),
    16: (1.475, -4.038e-03, -1.562e-02, 5.427e-03, -1.009e-03, 1.126e-04, -7.156e-06, 1.955e-07),
    17: (0.0, -4.313e-02, -4.123e-03, 3.655e-03, -6.054e-04, 4.615e-05, -1.677e-06, 2.263e-08),
    18: (-5.763, -3.246e-02, 5.083e-03, -5.534e-04, 4.285e-05, -2.364e-06, 8.313e-08, -1.317e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11561368B2/example-7")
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
