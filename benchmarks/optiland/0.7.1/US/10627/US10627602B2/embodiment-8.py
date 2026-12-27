"""US10627602B2/embodiment-8: miniature camera lens, 6 elements, 4.05 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.05 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.122, 0.674, (1.544, 55.9)),  # 1
    (-43.471, 0.031, None),
    (-28.82, 0.23, (1.66, 20.4)),
    (25.083, 0.2, None),
    (INF, 0.495, None),  # 5: stop
    (6.668, 0.252, (1.544, 55.9)),
    (4.581, 0.281, None),
    (-2.643, 0.385, (1.544, 55.9)),
    (-2.494, 0.031, None),
    (1.726, 0.519, (1.544, 55.9)),  # 10
    (1.753, 0.65, None),
    (3.089, 0.526, (1.639, 23.5)),
    (1.847, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.165, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.70129, -7.9981e-03, -8.0566e-03, -9.2931e-03, 2.1763e-02, -2.2931e-02, 6.4086e-03, 0.0),
    2: (-11.205, -3.0247e-01, 7.1732e-01, -9.794e-01, 7.452e-01, -2.988e-01, 4.9305e-02, 0.0),
    3: (90.0, -3.1e-01, 8.0721e-01, -1.2003e+00, 1.0022e+00, -4.3139e-01, 7.6382e-02, 0.0),
    4: (-90.0, -9.1029e-02, 1.7385e-01, -3.1873e-01, 2.8657e-01, -8.6901e-02, 0.0, 0.0),
    6: (14.342, -1.7389e-01, -4.1668e-02, 7.3999e-02, -1.4044e-02, 5.0048e-02, 0.0, 0.0),
    7: (3.727, -1.1155e-01, -8.9713e-02, 9.185e-02, -8.355e-02, 0.0, 0.0, 0.0),
    8: (-9.7068, 1.6449e-01, -1.624e-01, 6.6226e-02, -8.0463e-02, 3.2558e-02, -9.2918e-03, -6.163e-06),
    9: (-6.0997, -2.1474e-02, 5.7743e-02, -6.2398e-04, -7.0983e-02, 4.7467e-02, -2.2166e-03, 0.0),
    10: (-8.3928, -7.4489e-02, -3.4598e-02, 5.5892e-02, -4.7757e-02, 1.7683e-02, 3.4172e-04, -4.9608e-05),
    11: (-1.1923, -1.7757e-01, 7.5968e-02, -3.8184e-02, 1.3288e-02, -3.081e-03, 8.6324e-04, 0.0),
    12: (-0.034158, -2.1777e-01, 1.2061e-01, -5.9981e-02, 2.3698e-02, -6.1277e-03, 9.7679e-05, -3.5773e-06),
    13: (-7.8018, -9.6614e-02, 4.7908e-02, -2.0474e-02, 6.0972e-03, -1.0703e-03, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627602B2/embodiment-8")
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
