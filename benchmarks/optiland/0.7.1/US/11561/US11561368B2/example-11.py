"""US11561368B2/example-11: miniature camera lens, 9 elements, 5.71 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.71 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.311, 0.446, (1.5443, 55.9)),  # 1: stop
    (2.249, 0.071, None),
    (2.347, 0.627, (1.5443, 55.9)),
    (26.388, 0.03, None),
    (5.976, 0.25, (1.6707, 19.2)),  # 5
    (3.088, 0.437, None),
    (18.553, 0.42, (1.5443, 55.9)),
    (-571.209, 0.209, None),
    (61.417, 0.383, (1.5443, 55.9)),
    (21.345, 0.076, None),  # 10
    (-53.633, 0.468, (1.5443, 55.9)),
    (36.861, 0.27, None),
    (544.346, 0.421, (1.5443, 55.9)),
    (-3.849, 0.03, None),
    (5.474, 0.422, (1.6707, 19.2)),  # 15
    (5.769, 0.636, None),
    (-128.641, 0.829, (1.5443, 55.9)),
    (2.902, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.532, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8906, -6e-04, 5.633e-03, -7.3e-03, 6.067e-03, -3.163e-03, 7.955e-04, -8.404e-05),
    2: (-2.025, -2.97e-02, -5.537e-03, 5.886e-05, 1.156e-03, -4.889e-04, 5.507e-04, -1.607e-04),
    3: (-0.04247, -4.219e-02, -9.259e-03, 9.983e-04, 4.232e-04, 1.366e-03, -2.514e-04, -2.46e-05),
    4: (0.0, 3.553e-03, -8.131e-03, 7.936e-04, 3.41e-03, -1.752e-03, 2.262e-04, 8.853e-05),
    5: (-17.43, 1.182e-03, 5.592e-03, -6.318e-03, 5.562e-03, -3.872e-03, 1.564e-03, -2.313e-04),
    6: (-2.064, -2.293e-03, 1.297e-02, -4.571e-03, -1.835e-04, 8.027e-04, 2.588e-04, -1.402e-04),
    7: (153.6, -2.015e-02, -9.629e-03, 5.605e-03, -2.719e-03, -8.394e-04, 1.303e-03, -2.475e-04),
    8: (0.0, -3.375e-02, -7.682e-03, 1.496e-03, -1.519e-03, 6.608e-04, 4.753e-05, -1.225e-07),
    9: (-19380.0, -3.001e-02, -2.357e-02, 1.309e-02, -4.098e-03, -1.475e-03, 1.399e-03, -2.954e-04),
    10: (0.0, -4.443e-02, -1.505e-02, 3.338e-03, -6.09e-04, 4.371e-04, -1.177e-04, 2.402e-06),
    11: (0.0, -6.513e-02, 2.97e-03, -8.406e-04, 1.677e-03, -3.897e-04, 7.764e-05, -1.032e-05),
    12: (0.0, -5.125e-02, -1.249e-02, 1.774e-02, -7.616e-03, 1.81e-03, -2.378e-04, 1.429e-05),
    13: (65510.0, 3.023e-02, -2.221e-02, 7.09e-03, -2.2e-03, 4.958e-04, -7.127e-05, 4.099e-06),
    14: (-7.893, 4.207e-02, -1.348e-02, -5.583e-04, 9.437e-04, -1.913e-04, 1.595e-05, -5.162e-07),
    15: (0.0, 4.261e-03, -2.311e-02, 8.29e-03, -1.759e-03, 2.509e-04, -2.15e-05, 7.636e-07),
    16: (1.697, -3.987e-03, -1.558e-02, 5.426e-03, -1.008e-03, 1.126e-04, -7.169e-06, 1.946e-07),
    17: (-1127000.0, -4.414e-02, -4.099e-03, 3.656e-03, -6.054e-04, 4.614e-05, -1.678e-06, 2.272e-08),
    18: (-5.188, -3.217e-02, 5.061e-03, -5.536e-04, 4.291e-05, -2.363e-06, 8.295e-08, -1.32e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11561368B2/example-11")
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
