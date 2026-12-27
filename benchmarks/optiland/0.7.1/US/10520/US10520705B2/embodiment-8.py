"""US10520705B2/embodiment-8: miniature camera lens, 6 elements, 5.57 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.57 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.674, None),  # 1: stop
    (1.933, 0.959, (1.545, 56.1)),
    (7.506, 0.13, None),
    (10.884, 0.292, (1.671, 19.3)),
    (4.304, 0.41, None),  # 5
    (10.068, 0.382, (1.584, 28.2)),
    (8.329, 0.304, None),
    (7.259, 0.356, (1.614, 26)),
    (8.639, 0.518, None),
    (22.105, 0.682, (1.544, 56)),  # 10
    (-2.125, 0.307, None),
    (-4.845, 0.467, (1.534, 55.9)),
    (2.142, 0.0, None),
    (INF, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.577, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.12144, 3.1039e-03, -7.3393e-03, 1.5449e-02, -1.4499e-02, 6.5029e-03, -1.2028e-03, 0.0, 0.0, 0.0),
    3: (14.988, -5.4785e-02, 3.7492e-02, -1.7757e-02, 4.0917e-03, -6.6789e-04, 0.0, 0.0, 0.0, 0.0),
    4: (41.079, -8.6476e-02, 1.0885e-01, -6.7129e-02, 2.6973e-02, -6.6833e-03, 9.1229e-04, 0.0, 0.0, 0.0),
    5: (8.1569, -5.1698e-02, 6.8429e-02, -1.4711e-02, -1.207e-02, 7.6807e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-69.3, -7.2808e-02, 4.6954e-02, -5.8242e-02, 3.7306e-02, -1.4307e-02, 1.7886e-03, 0.0, 0.0, 0.0),
    7: (28.218, -1.0461e-01, 5.703e-02, -3.712e-02, -1.1595e-02, 2.7537e-02, -1.5306e-02, 2.92e-03, 0.0, 0.0),
    8: (-9.381, -1.2813e-01, 6.9861e-02, -5.0606e-02, 2.7736e-02, -9.2557e-03, 1.0535e-03, 5.0355e-05, 0.0, 0.0),
    9: (-1.3265, -1.1365e-01, 4.3143e-02, -2.3931e-02, 1.2949e-02, -3.6019e-03, 4.5951e-04, -2.1368e-05, 0.0, 0.0),
    10: (45.693, 3.827e-03, -3.4139e-02, 1.6044e-02, -5.6726e-03, 1.4436e-03, -2.0165e-04, 1.1268e-05, 2.054e-07, -3.3169e-08),
    11: (-5.9828, 3.0113e-02, -4.3573e-02, 2.5978e-02, -9.2633e-03, 2.1903e-03, -3.4195e-04, 3.3171e-05, -1.7766e-06, 3.951e-08),
    12: (-3.2097, -1.0563e-01, 3.9422e-02, -4.6536e-03, -2.8931e-04, 1.5537e-04, -2.0782e-05, 1.4342e-06, -5.2181e-08, 7.9413e-10),
    13: (-13.706, -7.2134e-02, 3.079e-02, -9.1266e-03, 1.7961e-03, -2.3645e-04, 2.0232e-05, -1.0576e-06, 3.0234e-08, -3.5861e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-8")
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
