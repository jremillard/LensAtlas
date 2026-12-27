"""US10942335B2/embodiment-5: wide-angle lens, 7 elements, 3.55 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.55 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.588, 0.401, (1.545, 56.1)),  # 1
    (5.33, 0.132, None),
    (INF, 0.167, None),  # 3: stop
    (-10.206, 0.536, (1.544, 56)),
    (-1.747, -0.256, None),  # 5
    (INF, 0.286, None),
    (-9.263, 0.3, (1.584, 28.2)),
    (3.949, 0.195, None),
    (18.962, 0.457, (1.544, 56)),
    (-66.486, 0.328, None),  # 10
    (-1.476, 0.82, (1.544, 56)),
    (-1.193, 0.03, None),
    (35.741, 0.533, (1.669, 19.4)),
    (3.909, 0.035, None),
    (1.508, 1.1, (1.534, 55.9)),  # 15
    (1.626, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.424, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.51059, 7.5801e-04, -3.8878e-02, 7.2247e-02, -1.1906e-01, 7.327e-02, -1.5677e-02, 0.0, 0.0, 0.0),
    2: (16.974, -3.8929e-02, -1.1666e-02, -9.1276e-02, 8.9765e-02, -1.2471e-02, -1.1706e-02, 0.0, 0.0, 0.0),
    4: (12.1, -4.698e-02, -4.1734e-02, -4.4589e-02, 2.2302e-01, -5.9478e-01, 4.5311e-01, 0.0, 0.0, 0.0),
    5: (-25.461, -4.7624e-01, 1.2493e+00, -3.123e+00, 4.4787e+00, -3.4726e+00, 1.1083e+00, 0.0, 0.0, 0.0),
    7: (-78.751, -6.1262e-02, 4.5592e-03, -1.1488e-01, -3.8122e-01, 1.0541e+00, -9.9909e-01, 3.3081e-01, 0.0, 0.0),
    8: (-78.237, -2.1541e-02, 3.0271e-02, -6.5946e-02, 3.5691e-02, 6.5391e-03, -1.0401e-02, 2.1084e-03, 0.0, 0.0),
    9: (-90.0, -1.2387e-01, 1.4771e-01, -3.9736e-01, 4.9297e-01, -2.7865e-01, 7.3957e-02, -7.5359e-03, 0.0, 0.0),
    10: (-90.0, -6.4285e-02, 1.7973e-01, -2.593e-01, 2.0385e-01, -9.4152e-02, 2.2565e-02, -2.1109e-03, 0.0, 0.0),
    11: (-6.163, -3.5197e-01, 7.1357e-01, -6.6121e-01, 4.1568e-01, -2.0007e-01, 6.9739e-02, -1.5688e-02, 1.9836e-03, -1.0613e-04),
    12: (-1.6637, -5.9432e-02, 5.2475e-02, -4.1302e-02, 2.2329e-02, -6.6674e-03, 1.4798e-03, -3.0029e-04, 4.1076e-05, -2.3468e-06),
    13: (52.977, 2.0665e-01, -1.7119e-01, 7.5477e-02, -2.1368e-02, 4.1234e-03, -5.7101e-04, 5.5472e-05, -3.2947e-06, 8.6724e-08),
    14: (-21.237, 2.039e-01, -1.6578e-01, 6.9897e-02, -1.8264e-02, 3.0602e-03, -3.2858e-04, 2.1795e-05, -8.1031e-07, 1.2877e-08),
    15: (-0.96078, -9.8688e-02, 2.8168e-02, -9.0625e-03, 2.0932e-03, -2.9789e-04, 2.5665e-05, -1.3094e-06, 3.6477e-08, -4.2837e-10),
    16: (-2.5701, -8.1911e-02, 3.5544e-02, -9.814e-03, 1.6763e-03, -1.7955e-04, 1.2141e-05, -5.0531e-07, 1.1842e-08, -1.1964e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10942335B2/embodiment-5")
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
