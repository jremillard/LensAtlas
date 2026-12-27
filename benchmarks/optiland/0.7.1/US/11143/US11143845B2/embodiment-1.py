"""US11143845B2/embodiment-1: miniature camera lens, 7 elements, 5.91 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.91 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.68, None),  # 1: stop
    (1.701, 0.822, (1.53, 60)),
    (3.818, 0.254, None),
    (-353.336, 0.18, (1.65, 21.8)),
    (6.41, 0.178, None),  # 5
    (INF, -0.107, None),
    (3.233, 0.467, (1.544, 56)),
    (9.3, 0.374, None),
    (-186.38, 0.406, (1.686, 18.4)),
    (21.124, 0.403, None),  # 10
    (10.204, 0.28, (1.582, 30.2)),
    (18.313, 0.55, None),
    (218.818, 0.708, (1.686, 18.4)),
    (84.001, 0.405, None),
    (-3.232, 0.406, (1.53, 60)),  # 15
    (-68.33, 0.2, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.434, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.21524, -9.7148e-03, 2.1527e-02, -4.4696e-02, 5.0346e-02, -3.2668e-02, 1.1141e-02, -1.5436e-03, 0.0, 0.0),
    3: (5.3406, 2.5764e-03, -5.3325e-03, 9.1336e-03, -7.9891e-03, -1.1603e-03, 4.0722e-03, 0.0, 0.0, 0.0),
    4: (-0.0000000000022027, 8.4319e-03, 2.6114e-02, -3.2446e-02, 2.2748e-02, -1.3687e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-36.905, -3.6772e-02, 1.1198e-01, -9.7689e-02, 2.5162e-02, 5.1688e-02, -3.8306e-02, 1.0026e-02, 0.0, 0.0),
    7: (-1.2246, -7.9759e-02, 6.1148e-02, 2.0405e-02, -1.2273e-01, 1.2727e-01, -5e-02, 6.549e-03, 0.0, 0.0),
    8: (17.068, -3.6418e-02, 1.2573e-02, -3.5136e-02, 4.1496e-02, -3.5977e-02, 1.5194e-02, -2.1784e-03, 0.0, 0.0),
    9: (10.0, -6.0377e-02, -1.5736e-01, 3.9095e-01, -5.5771e-01, 4.251e-01, -1.6799e-01, 2.6185e-02, 0.0, 0.0),
    10: (-72.903, -6.521e-02, -4.5878e-02, 8.3252e-02, -7.5799e-02, 3.5836e-02, -7.6647e-03, 5.8198e-04, 0.0, 0.0),
    11: (6.9994, -2.487e-02, -4.896e-02, 3.6368e-02, -1.7813e-02, 4.3105e-03, -4.177e-04, 1.0007e-05, 0.0, 0.0),
    12: (4.5896, -1.8677e-02, -2.0443e-02, 1.7092e-02, -5.878e-03, 1.0491e-03, -9.4069e-05, 3.2057e-06, 0.0, 0.0),
    13: (-0.0000000000017337, -6.917e-02, 7.8059e-03, 1.2604e-03, -5.0514e-05, -9.979e-05, 2.2707e-05, -2.1851e-06, 9.7809e-08, -1.6351e-09),
    14: (-11.679, -5.3726e-02, 4.0841e-03, 2.0511e-03, -6.4013e-04, 4.8739e-05, 6.5103e-06, -1.3662e-06, 8.3944e-08, -1.7756e-09),
    15: (-0.79524, -3.2349e-02, 1.2548e-02, -1.1601e-03, -1.0305e-04, 3.6304e-05, -4.0445e-06, 2.393e-07, -7.5216e-09, 9.8139e-11),
    16: (90.0, -3.9728e-02, 1.893e-02, -6.0834e-03, 1.2443e-03, -1.6602e-04, 1.4465e-05, -7.9751e-07, 2.5348e-08, -3.534e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11143845B2/embodiment-1")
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
