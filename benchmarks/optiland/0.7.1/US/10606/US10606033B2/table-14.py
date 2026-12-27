"""US10606033B2/table-14: miniature camera lens, 7 elements, 3.346 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.346 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.54000753, 1.542, (1.497, 81.61)),  # 1
    (8.130670042, 4.052, None),
    (42.6600462, 1.174, (1.497, 81.61)),
    (5.141353862, 4.53, None),
    (-16.18068305, 7.11, (1.583, 30.2)),  # 5
    (-8.232796061, -0.007, None),
    (INF, 1.334, None),  # 7: stop
    (10.48046817, 3.934, (1.565, 58)),
    (-6.6487022, 0.807, None),
    (-19.37453025, 1.268, (1.661, 20.4)),  # 10
    (4.35425175, 0.337, None),
    (9.015757257, 2.638, (1.565, 58)),
    (-31.31763855, 0.05, None),
    (6.823404226, 3.175, (1.565, 54.5)),
    (-103.6560564, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.212, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-26.40315, -1.340098e-03, 2.940553e-05, -8.52575e-07, 1.682904e-08),
    6: (-5.005242, -9.149564e-04, 3.185717e-05, -9.181561e-07, 1.707379e-08),
    8: (-4.876867, 6.710561e-04, 8.992586e-07, 2.733277e-07, -1.482143e-08),
    9: (-11.10891, -6.687328e-04, 1.651346e-05, -1.890263e-07, -9.801202e-09),
    10: (14.04491, -7.323605e-04, 1.732376e-06, -2.454137e-07, 2.942279e-08),
    11: (-7.093979, 4.233795e-04, -6.767011e-06, 7.110177e-07, -2.290236e-08),
    12: (-26.33995, 1.573706e-03, 1.268394e-05, -1.370408e-06, 7.63176e-09),
    13: (15.4476, 2.359075e-04, 4.64538e-06, -3.187194e-07, -1.442624e-09),
    14: (-0.1255719, -1.315572e-04, 9.747473e-06, 8.207641e-07, -1.917849e-08),
    15: (50.0, 1.432773e-03, 4.487692e-05, 4.352468e-07, 8.983065e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606033B2/table-14")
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
