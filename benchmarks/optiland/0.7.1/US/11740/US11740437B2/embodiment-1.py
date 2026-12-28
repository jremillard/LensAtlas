"""US11740437B2/embodiment-1: miniature camera lens, 5 elements, 5.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.0968, 0.6555, (1.45, 31.2)),  # 1
    (4.2665, 0.168, None),
    (INF, -0.1379, None),  # 3: stop
    (1.7183, 0.6107, (1.5, 30.7)),
    (3.7531, 0.2519, None),  # 5
    (-2.5108, 0.463, (1.71, 19)),
    (-2.6876, 0.03, None),
    (6.1828, 0.23, (1.7, 19)),
    (2.996, 2.2511, None),
    (-6.2247, 0.4213, (1.62, 24.6)),  # 10
    (9.2328, 0.2747, None),
    (INF, 0.11, (1.52, 64.2)),
    (INF, 0.1841, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (0.0, 1.5841e-02, -1.1955e-01, 4.2551e-01, -9.6424e-01, 1.3875e+00, -1.3087e+00, 8.1557e-01, -3.3236e-01, 8.5126e-02, -1.2428e-02, 7.8846e-04),
    2: (0.0, -1.2992e-01, 1.4215e-01, -1.4975e-01, 2.0352e-01, -2.8902e-01, 2.7396e-01, -1.5587e-01, 5.1788e-02, -9.3024e-03, 6.9927e-04, 0.0),
    4: (0.0, -1.1669e-01, 2.0431e-02, 1.7265e-01, -4.1447e-01, 5.3109e-01, -4.9913e-01, 3.5127e-01, -1.6237e-01, 4.1848e-02, -4.4856e-03, 0.0),
    5: (0.0, -4.3744e-02, 5.3335e-02, -8.6596e-01, 3.5243e+00, -7.4965e+00, 9.3934e+00, -7.1602e+00, 3.2657e+00, -8.2019e-01, 8.7366e-02, 0.0),
    6: (0.0, 1.475e-01, -3.3476e-01, 1.2366e+00, -2.6247e+00, 3.2954e+00, -2.5124e+00, 1.1433e+00, -2.8862e-01, 3.3159e-02, -7.497e-04, 0.0),
    7: (0.0, -2.1275e-02, 2.408e-01, 1.0377e+00, -6.1218e+00, 1.4461e+01, -2.017e+01, 1.7834e+01, -9.867e+00, 3.1289e+00, -4.3444e-01, 0.0),
    8: (0.0, -3.5706e-01, 8.6945e-02, 3.6393e+00, -1.5742e+01, 3.475e+01, -4.7093e+01, 4.0745e+01, -2.2033e+01, 6.8071e+00, -9.1934e-01, 0.0),
    9: (0.0, -2.3104e-01, 2.2868e-01, 3.154e-01, -7.7205e-01, -7.0355e-01, 4.5027e+00, -6.9373e+00, 5.3041e+00, -2.076e+00, 3.3206e-01, 0.0),
    10: (0.0, -3.3662e-02, -6.8033e-02, 9.8084e-02, -7.5623e-02, 3.801e-02, -1.2621e-02, 2.7239e-03, -3.6598e-04, 2.7758e-05, -9.0734e-07, 0.0),
    11: (0.0, -1.075e-01, 1.1582e-01, -1.344e-01, 1.0098e-01, -4.9802e-02, 1.6369e-02, -3.5631e-03, 4.9448e-04, -3.9729e-05, 1.4103e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11740437B2/embodiment-1")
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
