"""US9857559B2/embodiment-5: miniature camera lens, 6 elements, 5.42 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.42 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.418, None),  # 1: stop
    (1.655, 0.601, (1.535, 55.7)),
    (6.736, 0.071, None),
    (10.246, 0.23, (1.65, 21.4)),
    (3.071, 0.598, None),  # 5
    (1.631, 0.551, (1.544, 55.9)),
    (2.473, 0.549, None),
    (-2.305, 0.2, (1.544, 55.9)),
    (-2.717, 0.2, None),
    (3.315, 0.238, (1.544, 55.9)),  # 10
    (3.251, 0.632, None),
    (-1.804, 0.806, (1.535, 55.7)),
    (-6.679, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.147, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.43616, -1.222e-02, -2.322e-02, 5.7066e-02, -9.6752e-02, 6.7099e-02, -1.9418e-02),
    3: (-1.0, -8.841e-02, 1.5973e-01, -6.1857e-02, -1.6488e-01, 2.0231e-01, -6.8664e-02),
    4: (13.577, -1.7082e-01, 3.583e-01, -2.7622e-01, -7.0033e-03, 1.3979e-01, -5.8961e-02),
    5: (-12.145, -8.0685e-02, 2.5427e-01, -2.0426e-01, 5.3188e-02, 5.1809e-02, -3.1468e-02),
    6: (-2.924, -1.5974e-02, 1.8284e-02, -2.7264e-02, 5.5564e-02, -4.6149e-02, 1.6014e-02),
    7: (-1.0, -7.4788e-02, -5.3216e-02, 2.6338e-02, -4.054e-05, -2.0941e-02, 1.3043e-02),
    8: (1.4461, 1.6807e-01, -3.9083e-01, 4.5244e-01, -3.5241e-01, 1.4616e-01, -3.5575e-02),
    9: (1.8665, 9.3275e-02, -1.5366e-01, 1.8712e-01, -7.7037e-02, 1.3536e-02, -1.3044e-02),
    10: (-50.0, -3.5624e-01, 4.4013e-02, -3.2451e-02, 3.9325e-02, 2.9391e-03, -7.4786e-03),
    11: (-47.148, -2.9584e-01, 5.6045e-02, 1.1562e-02, -1.4446e-02, 1.5624e-02, -1.7771e-03),
    12: (-1.2183, -1.2495e-01, 1.5797e-02, 1.5745e-03, 5.8587e-03, -1.5646e-02, 7.36e-03),
    13: (4.093, -1.3358e-01, 4.5014e-02, -8.0235e-03, -5.7257e-04, 3.8901e-05, 7.0461e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857559B2/embodiment-5")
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
