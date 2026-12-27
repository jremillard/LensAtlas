"""US11099359B2/embodiment-9: miniature camera lens, 5 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3901, None),  # 1: stop
    (1.697, 0.7939, (1.546, 54.11)),
    (13.8632, 0.0781, None),
    (-28.1581, 0.2175, (1.666, 20.37)),
    (9.7642, 0.3299, None),  # 5
    (INF, 0.4453, (1.666, 20.37)),
    (INF, 0.3356, None),
    (-3.6704, 0.5685, (1.546, 54.11)),
    (-1.5774, 0.0318, None),
    (23.7152, 0.4492, (1.666, 20.37)),  # 10
    (17.7582, 0.2055, None),
    (3.2494, 0.4073, (1.546, 54.11)),
    (1.2053, 0.4931, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4244, None),  # 15
    (INF, -0.003336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.8185, 1.6538e-02, 1.2302e-02, -3.4489e-02, 7.4969e-02, -1.2177e-01, 1.1672e-01, -6.417e-02, 1.4172e-02, 0.0),
    3: (-0.6, -9.9455e-02, 9.4731e-02, 1.686e-02, -2.2756e-01, 2.5034e-01, -8.1734e-02, -2.1269e-02, 1.3364e-02, 0.0),
    4: (-0.6, -1.265e-01, 2.94e-01, -1.8707e-01, -1.5843e-01, 4.0089e-01, -2.6578e-01, 6.3634e-02, 0.0, 0.0),
    5: (-47.469, -6.8107e-02, 1.9308e-01, 1.3381e-01, -1.2938e+00, 2.9317e+00, -3.3877e+00, 2.0573e+00, -5.1443e-01, 0.0),
    6: (21.8508, -1.7162e-01, 2.1166e-01, -9.1907e-01, 2.1468e+00, -2.9078e+00, 2.0952e+00, -6.18e-01, 0.0, 0.0),
    7: (-14.7928, -1.113e-01, 7.1309e-02, -1.8173e-01, 2.7574e-01, -2.7458e-01, 1.9179e-01, -7.8634e-02, 1.3493e-02, 0.0),
    8: (0.2881, -6.9868e-02, 1.4312e-01, -3.7829e-02, -3.8095e-01, 6.9391e-01, -5.4651e-01, 2.1431e-01, -3.4511e-02, 0.0),
    9: (-0.949, 2.8209e-02, -6.7303e-03, -1.3755e-01, 2.9779e-01, -3.0207e-01, 1.6832e-01, -4.8023e-02, 5.4252e-03, 0.0),
    10: (-6.0, 1.9997e-01, -3.6379e-01, 1.9075e-01, 4.0051e-02, -1.3033e-01, 8.7905e-02, -3.0791e-02, 5.9086e-03, -4.951e-04),
    11: (-6.0, 3.2598e-01, -5.755e-01, 5.0415e-01, -2.9016e-01, 1.1227e-01, -2.8619e-02, 4.5773e-03, -4.1363e-04, 1.6011e-05),
    12: (-1.1725, -1.6338e-01, -5.865e-02, 9.6884e-02, -4.1593e-02, 8.6131e-03, -8.1068e-04, 1.7741e-06, 5.5012e-06, -3.0024e-07),
    13: (-5.4787, -1.4715e-01, 6.3568e-02, -2.728e-02, 1.2986e-02, -4.6528e-03, 1.0473e-03, -1.4022e-04, 1.0242e-05, -3.143e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-9")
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
