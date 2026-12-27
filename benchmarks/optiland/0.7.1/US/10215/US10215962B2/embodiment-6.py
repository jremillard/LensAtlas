"""US10215962B2/embodiment-6: miniature camera lens, 6 elements, 1.38 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.38 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.622, 0.8, (1.545, 56.1)),  # 1
    (0.821, 2.361, None),
    (-22.932, 0.781, (1.66, 20.4)),
    (-4.861, 0.243, None),
    (-3.21, 1.5, (1.639, 23.3)),  # 5
    (-2.257, -0.163, None),
    (INF, 0.447, None),  # 7: stop
    (4.142, 1.488, (1.544, 56)),
    (-1.351, 0.035, None),
    (-1.105, 0.62, (1.66, 20.4)),  # 10
    (-19.275, 0.162, None),
    (INF, 0.05, None),
    (2.417, 2.26, (1.544, 56)),
    (-5.149, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.586, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.0218, -4.7146e-03, 3.3907e-04, -9.5116e-06, 1.0422e-07, 0.0, 0.0, 0.0),
    2: (-1.3888, 9.4065e-02, 1.4723e-02, -5.136e-03, 0.0, 0.0, 0.0, 0.0),
    3: (90.0, -1.2658e-02, -8.5867e-03, -7.3992e-03, 7.6975e-03, -1.5071e-03, -5.2374e-06, 0.0),
    4: (4.1159, 3.5273e-02, -4.5543e-02, 5.8093e-02, -3.8095e-02, 1.4756e-02, -7.1921e-04, 0.0),
    5: (-26.249, -6.1309e-02, 6.0739e-02, -5.7888e-02, 3.5967e-02, -9.13e-03, 0.0, 0.0),
    6: (-7.75, -1.0083e-01, 6.6917e-02, -6.4351e-02, 4.421e-02, -1.3259e-02, 0.0, 0.0),
    8: (-89.99, 9.4583e-02, -2.0696e-01, 2.3722e-01, -1.5991e-01, 4.0983e-02, 0.0, 0.0),
    9: (-0.54727, -1.5526e-01, 3.0213e-01, -2.0231e-01, 4.9009e-02, 1.26e-03, -1.3563e-03, 0.0),
    10: (-1.5601, 2.9839e-02, -3.8186e-02, 1.3439e-01, -1.6254e-01, 7.7681e-02, -1.2843e-02, 0.0),
    11: (-56.629, 1.5485e-01, -1.6714e-01, 1.1885e-01, -5.6332e-02, 1.6454e-02, -2.6557e-03, 1.8197e-04),
    13: (-3.2369, -1.579e-02, 6.7045e-03, -2.8854e-04, -3.8047e-04, 1.1693e-04, -1.4784e-05, 7.109e-07),
    14: (-1.691, -5.7977e-02, 3.4316e-02, -1.202e-02, 2.9838e-03, -4.2298e-04, 2.7743e-05, -5.4969e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215962B2/embodiment-6")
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
