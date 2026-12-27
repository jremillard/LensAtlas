"""US9733456B1/embodiment-5: miniature camera lens, 6 elements, 6.818 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.818 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (6.054473625, 0.971, (1.545, 55.96)),
    (16.33961294, 0.0, None),
    (INF, 0.662, None),
    (10.39974841, 0.42, (1.642, 22.46)),  # 5
    (6.295701047, 0.252, None),
    (43.99183051, 0.857, (1.545, 55.96)),
    (13.26996207, 0.183, None),
    (4.975729887, 1.092, (1.545, 55.96)),
    (-33.0761599, 0.922, None),  # 10
    (-3.991844016, 1.6, (1.545, 55.96)),
    (-1.921030894, 0.1, None),
    (4.320912745, 1.253, (1.642, 22.46)),
    (1.761745087, 1.438, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-4.41894, 2.252475e-03, -6.505868e-04, 1.833841e-04, 1.189975e-05, -4.407056e-05, 1.360303e-05, -1.444053e-06, 1.181645e-09),
    3: (0.0, -5.239343e-03, 8.1387e-04, -1.023717e-03, 4.593953e-04, -1.354983e-04, 2.061922e-05, -1.395661e-06, 0.0),
    5: (0.0, -1.686261e-02, -1.471084e-03, -1.844313e-04, 3.259323e-04, -1.213574e-04, 1.871859e-05, -1.240292e-06, 0.0),
    6: (-19.36422, -1.834106e-03, -2.319278e-03, 2.79582e-04, 6.994926e-05, -2.610727e-05, 2.744419e-06, -9.844722e-08, 0.0),
    7: (0.0, -2.226075e-03, 1.190897e-03, -1.659169e-04, -1.367462e-04, 5.082152e-05, -7.350941e-06, 3.83323e-07, 0.0),
    8: (0.0, -2.638229e-02, 3.317432e-03, -3.963888e-04, -2.85066e-05, 1.683622e-05, -2.305067e-06, 1.151811e-07, 0.0),
    9: (-1.161453, -1.905956e-02, 3.192007e-03, -1.060322e-03, 1.896054e-04, -2.079801e-05, 1.346602e-06, -3.638897e-08, 0.0),
    10: (0.0, -3.336005e-03, 2.197793e-03, -9.968606e-04, 1.644157e-04, -1.469327e-05, 7.274876e-07, -1.533155e-08, 0.0),
    11: (0.2247485, -9.495785e-03, 2.619415e-03, -1.451032e-04, -1.01089e-04, 2.25776e-05, -1.695252e-06, 4.423218e-08, 0.0),
    12: (-1.205081, 1.090251e-02, -2.78611e-03, 4.633832e-04, -6.582893e-05, 5.823557e-06, -2.393777e-07, 3.353381e-09, 0.0),
    13: (-19.9164, 6.580525e-03, -1.93071e-03, 2.184462e-04, -1.658043e-05, 7.931228e-07, -2.110145e-08, 2.334301e-10, 0.0),
    14: (-4.126563, -1.28742e-03, -1.417389e-04, 1.320473e-05, -5.736614e-07, 1.40271e-08, -1.914579e-10, 1.144824e-12, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733456B1/embodiment-5")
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
