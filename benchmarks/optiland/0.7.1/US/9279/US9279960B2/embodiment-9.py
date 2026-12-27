"""US9279960B2/embodiment-9: miniature camera lens, 6 elements, 4.65 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.65 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.351, None),  # 1: stop
    (1.758, 0.642, (1.544, 55.9)),
    (78.128, 0.092, None),
    (5.186, 0.24, (1.65, 21.5)),
    (2.209, 0.786, None),  # 5
    (7.805, 0.258, (1.65, 21.5)),
    (7.065, 0.374, None),
    (-10.356, 0.503, (1.544, 55.9)),
    (-25.176, 0.04, None),
    (-13.109, 0.352, (1.544, 55.9)),  # 10
    (-22.599, 0.04, None),
    (1.812, 1.239, (1.535, 55.7)),
    (1.784, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.237, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.5582, -7.6163e-03, -3.0508e-04, -8.4381e-03, 1.0013e-02, -6.2738e-03, 1.1113e-03, 7.4757e-05),
    3: (-1.0, -6.207e-04, 4.0563e-02, -5.3275e-02, 3.5826e-02, -1.003e-03, -1.3319e-02, 5.033e-03),
    4: (-5.0601, -5.7505e-02, 9.5049e-02, -8.8713e-02, 5.087e-02, -1.7958e-02, 5.3502e-03, -2.8352e-03),
    5: (-5.8896, 1.3038e-02, 7.2119e-02, -8.2578e-02, 9.5037e-02, -5.4161e-02, 7.947e-03, 6.0702e-03),
    6: (3.0, -7.1032e-02, -3.4853e-02, 4.1022e-02, -1.9148e-02, -1.4833e-02, 2.0969e-02, -5.8652e-03),
    7: (-61.937, -4.2683e-02, -5.7453e-02, 7.0327e-02, -4.2431e-02, 7.3507e-03, 4.8288e-03, -1.5688e-03),
    8: (2.9728, -1.2998e-01, 6.0568e-02, -1.006e-02, 2.5186e-03, -4.9514e-04, -2.1167e-04, 4.563e-05),
    9: (-20.0, -3.6244e-01, 3.6706e-01, -2.8969e-01, 1.5777e-01, -4.9719e-02, 8.1587e-03, -5.4746e-04),
    10: (2.8064, 1.3678e-01, -8.8403e-02, 6.6513e-03, 7.2116e-03, -2.3068e-03, 2.7883e-04, -1.2696e-05),
    11: (-0.45964, 2.008e-01, -1.5224e-01, 5.1654e-02, -9.0705e-03, 6.8661e-04, 3.5484e-07, -1.8736e-06),
    12: (-2.244, -2.0169e-01, 8.8776e-02, -1.9452e-02, 2.1922e-03, -1.1071e-04, 6.5573e-07, 9.11e-08),
    13: (-3.5442, -6.2179e-02, 1.4641e-02, -2.5981e-03, 3.8903e-04, -4.2574e-05, 2.64e-06, -6.7139e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9279960B2/embodiment-9")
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
