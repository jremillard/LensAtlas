"""US10571661B2/embodiment-1: miniature camera lens, 8 elements, 3.94 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.94 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.928, 0.525, (1.545, 56)),  # 1
    (3.478, 0.081, None),
    (INF, 0.068, None),  # 3: stop
    (2.506, 0.2, (1.671, 19.5)),
    (1.79, 0.116, None),  # 5
    (1.963, 0.446, (1.544, 56)),
    (5.527, 0.056, None),
    (INF, 0.354, None),
    (186.578, 0.262, (1.671, 19.5)),
    (9.516, 0.118, None),  # 10
    (-4.54, 0.584, (1.544, 56)),
    (-1.6, 0.08, None),
    (4.352, 0.345, (1.671, 19.5)),
    (2.408, 0.412, None),
    (1.619, 0.346, (1.544, 56)),  # 15
    (1.746, 0.388, None),
    (-2.844, 0.369, (1.535, 55.8)),
    (17.81, 0.23, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.107, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.075558, 1.973e-03, -1.5553e-02, 5.9626e-03, 2.7832e-03, -9.8246e-03, 2.6039e-03, 0.0, 0.0, 0.0),
    2: (0.18388, -5.936e-02, 3.7091e-02, -7.6079e-02, 4.5418e-02, -9.5835e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-26.199, -6.8861e-03, 4.056e-03, -4.7529e-02, 3.8138e-02, 5.1832e-03, -5.6365e-03, 0.0, 0.0, 0.0),
    5: (-12.691, -1.7037e-02, 7.8752e-02, -1.5539e-01, 1.4312e-01, -5.8462e-02, 1.1309e-02, 0.0, 0.0, 0.0),
    6: (-7.7466, -9.3162e-03, 7.6992e-02, -1.511e-01, 1.312e-01, -8.1055e-02, 2.4939e-02, 0.0, 0.0, 0.0),
    7: (7.7477, -3.1641e-02, 9.5138e-04, -1.197e-02, 1.3892e-03, -1.3668e-02, 6.9141e-03, 0.0, 0.0, 0.0),
    9: (90.0, -2.2585e-01, 3.4023e-01, -8.9321e-01, 1.2667e+00, -9.2388e-01, 3.1985e-01, -4.007e-02, 0.0, 0.0),
    10: (46.461, -3.3182e-01, 9.4694e-01, -2.0248e+00, 2.2813e+00, -1.371e+00, 4.1316e-01, -4.8397e-02, -1.5452e-04, 0.0),
    11: (8.9348, -2.16e-01, 1.2471e+00, -2.6063e+00, 2.8342e+00, -1.7268e+00, 5.8535e-01, -1.0137e-01, 6.8673e-03, 0.0),
    12: (-1.4561, 1.6542e-01, -1.4906e-01, 3.8163e-02, 1.8765e-02, -1.5067e-02, 4.5369e-03, -6.0201e-04, 0.0, 0.0),
    13: (2.4347, 1.1748e-01, -2.5447e-01, 2.6251e-01, -2.119e-01, 1.1213e-01, -3.5496e-02, 5.9114e-03, -3.8549e-04, 0.0),
    14: (-6.0993, -6.9686e-02, 7.988e-02, -8.254e-02, 3.8046e-02, -8.7322e-03, 9.0885e-04, -2.7497e-05, 0.0, 0.0),
    15: (-4.1418, -1.3863e-01, 7.9691e-02, -1.6087e-01, 1.3947e-01, -6.0268e-02, 1.4826e-02, -2.1253e-03, 1.6577e-04, -5.442e-06),
    16: (-3.2044, -1.979e-01, 1.6085e-01, -1.9432e-01, 1.4107e-01, -5.5445e-02, 1.2492e-02, -1.6295e-03, 1.1495e-04, -3.4029e-06),
    17: (-14.099, -3.3084e-01, 5.0767e-01, -3.9883e-01, 1.8861e-01, -5.5035e-02, 9.9004e-03, -1.0681e-03, 6.3408e-05, -1.5944e-06),
    18: (-69.116, -2.0709e-01, 2.5648e-01, -1.472e-01, 4.7769e-02, -9.5115e-03, 1.1905e-03, -9.1817e-05, 4.0079e-06, -7.6158e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-1")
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
