"""US10139602B2/embodiment-4: miniature camera lens, 5 elements, 2.493 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.493 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.55153559, 1.739, (1.564, 60.67)),  # 1
    (4.851306775, 7.206, None),
    (-9.600820766, 13.068, (2.001, 29.13)),
    (-12.44939608, 7.301, None),
    (INF, 2.403, None),  # 5: stop
    (9.252496997, 7.668, (1.538, 74.7)),
    (-4.303454839, 0.05, None),
    (-5.321707354, 0.525, (2.003, 19.32)),
    (-21.49281465, 2.72, None),
    (6.913583693, 5.063, (1.801, 34.97)),  # 10
    (-99.95565768, 0.6, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 1.159, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.336741, 2.42582e-05, -1.263797e-07, -1.058738e-09, 5.669801e-12),
    2: (-0.4489416, -2.58847e-04, -1.586017e-05, 4.948404e-07, -9.582254e-09),
    3: (-0.2509734, 6.916502e-05, 7.092296e-06, -1.084805e-07, 2.568878e-10),
    4: (-1.015818, 6.19991e-05, 1.200966e-07, -1.367562e-08, 8.859395e-11),
    6: (0.7538384, 1.057352e-04, -1.717556e-05, 8.998194e-07, -7.156188e-08),
    7: (-0.5444393, 2.522186e-03, -4.296169e-05, -2.101302e-06, 9.208966e-08),
    8: (-1.572064, 9.01641e-04, 4.745843e-05, -4.080696e-06, -3.415357e-08),
    9: (-31.20855, 4.743357e-04, 5.849748e-05, 1.445734e-07, -1.190223e-07),
    10: (0.08895273, -3.981542e-04, 4.908479e-06, -4.101328e-08, -5.201461e-10),
    11: (-2.405054, 1.54e-03, -4.004867e-05, -6.716699e-07, 6.442725e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139602B2/embodiment-4")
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
