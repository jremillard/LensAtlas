"""US9977222B2/embodiment-5: miniature camera lens, 6 elements, 3.95 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.95 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.306, None),  # 1: stop
    (1.397, 0.49, (1.544, 55.9)),
    (5.114, 0.111, None),
    (4.592, 0.225, (1.639, 23.5)),
    (2.116, 0.17, None),  # 5
    (INF, 0.026, None),
    (4.519, 0.418, (1.544, 55.9)),
    (-13.924, 0.208, None),
    (-1.925, 0.31, (1.639, 23.5)),
    (-2.263, 0.253, None),  # 10
    (3.443, 0.399, (1.544, 55.9)),
    (3.185, 0.325, None),
    (2.782, 0.55, (1.544, 55.9)),
    (1.575, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.24898, 1.377e-02, -2.9989e-02, 2.3487e-01, -6.6339e-01, 8.7875e-01, -4.6378e-01, 0.0),
    3: (-3.6044, -1.9421e-01, 4.58e-01, -1.0266e+00, 1.825e+00, -1.9049e+00, 7.2781e-01, 0.0),
    4: (-52.73, -3.6797e-01, 1.0026e+00, -1.7916e+00, 2.7753e+00, -2.8936e+00, 1.2481e+00, 0.0),
    5: (-32.485, 5.7987e-02, -1.3364e-01, 9.3016e-01, -1.4006e+00, 9.4498e-01, -1.84e-01, 0.0),
    7: (-0.033159, -1.2067e-01, -1.482e-01, 7.0117e-01, -1.5463e+00, 1.7837e+00, -7.0981e-01, 0.0),
    8: (53.448, -4.5723e-02, 1.1295e-01, -5.2418e-01, 4.7689e-01, 2.5783e-01, -5.6009e-01, 2.3892e-01),
    9: (-2.3409, 2.8199e-02, 2.2055e-01, -6.9374e-01, 8.7807e-01, -4.3814e-01, 4.896e-02, 0.0),
    10: (-9.2901, -9.5121e-02, 2.168e-01, -4.1628e-01, 5.5284e-01, -3.5377e-01, 9.6761e-02, -8.2319e-03),
    11: (-4.6563, -6.3834e-02, -7.5201e-02, -1.8643e-02, 7.0085e-02, -4.8807e-02, 7.297e-03, 1.297e-03),
    12: (-26.137, 4.3787e-02, -1.7331e-01, 1.231e-01, -4.6184e-02, 5.7871e-03, 1.0976e-03, -2.5978e-04),
    13: (-1.5397, -2.7963e-01, 7.1739e-02, 5.2214e-03, -5.3665e-03, 9.8204e-04, -7.5446e-05, 2.0456e-06),
    14: (-1.0476, -2.7773e-01, 1.3261e-01, -5.2838e-02, 1.5225e-02, -2.7471e-03, 2.6802e-04, -1.0624e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977222B2/embodiment-5")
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
