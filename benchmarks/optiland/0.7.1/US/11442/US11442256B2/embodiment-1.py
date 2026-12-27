"""US11442256B2/embodiment-1: miniature camera lens, 5 elements, 5.52 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.52 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.436, None),  # 1: stop
    (1.425, 0.762, (1.544, 56)),
    (8.953, 0.047, None),
    (-14.927, 0.2, (1.653, 20.5)),
    (-23.449, 0.458, None),  # 5
    (INF, 0.084, None),
    (-2.567, 0.202, (1.689, 17.6)),
    (-15.239, 1.007, None),
    (-13.914, 0.68, (1.654, 19.8)),
    (-3.099, 0.271, None),  # 10
    (-2.974, 0.296, (1.544, 56)),
    (14.074, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.539, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.09197, -1.637e-02, 5.75e-02, -1.864e-01, 3.2327e-01, -3.3535e-01, 1.8277e-01, -4.2461e-02, 0.0),
    3: (0.0, 1.6879e-02, 1.2021e-01, -2.1646e-01, 1.2241e-01, -2.2083e-02, -3.8747e-03, 0.0, 0.0),
    4: (0.0, 1.0856e-01, 1.004e-01, -1.1017e-01, 3.8677e-02, 2.767e-02, -1.9094e-02, 0.0, 0.0),
    5: (50.975, 1.4382e-01, -1.9027e-02, 3.1551e-01, -6.4596e-01, 7.2729e-01, -3.1057e-01, 0.0, 0.0),
    7: (-52.123, 4.0795e-02, 4.2014e-01, -1.1671e+00, 1.3011e+00, -6.1341e-01, 0.0, 0.0, 0.0),
    8: (0.0, 4.1781e-01, -4.6802e-01, 9.493e-01, -1.7771e+00, 1.8427e+00, -7.6198e-01, 0.0, 0.0),
    9: (18.511, 2.1036e-03, -2.7842e-03, -4.3478e-02, 5.4208e-02, -4.1434e-02, 1.8032e-02, -2.9933e-03, 0.0),
    10: (-0.40643, 1.1523e-02, -4.2281e-02, 2.7968e-02, -7.8068e-03, -4.0798e-03, 2.9851e-03, -4.5343e-04, 0.0),
    11: (-1.0, -9.2092e-02, -7.3795e-02, 1.9835e-01, -1.5732e-01, 6.8181e-02, -1.786e-02, 2.7933e-03, -2.127e-04),
    12: (0.0, -1.2271e-01, 1.1797e-02, 6.3323e-02, -6.071e-02, 2.911e-02, -8.1701e-03, 1.2652e-03, -8.3328e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11442256B2/embodiment-1")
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
