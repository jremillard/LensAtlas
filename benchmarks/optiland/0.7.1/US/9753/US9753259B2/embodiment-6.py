"""US9753259B2/embodiment-6: camera lens, 6 elements, 2.444 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.444 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.73725, 1.769099, (1.497, 81.61)),  # 1
    (9.30979, 1.213527, None),
    (11.28133, 2.000545, (1.565, 58)),
    (2.44067, 3.539669, None),
    (8.99034, 8.952897, (2.00272, 19.32)),  # 5
    (5.81026, 0.853199, None),
    (INF, 0.05, None),  # 7: stop
    (7.48448, 2.086861, (1.565, 58)),
    (-5.57661, 0.412171, None),
    (5.29685, 1.962138, (1.497, 81.61)),  # 10
    (-12.5586, 2.295313, None),
    (-45.7341, 3.48915, (1.65, 21.4)),
    (-7.93795, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.025399, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.878141, 4.60534e-04, -7.14692e-06, -7.24993e-08, 4.04555e-10),
    4: (-0.744684, 8.6387e-04, -1.1438e-05, 2.81209e-06, -5.15683e-07),
    8: (11.901861, -6.39244e-03, -6.5314e-04, -1.88084e-05, -4.19272e-05),
    9: (-1.175121, -2.0682e-03, -1.82876e-04, 6.72122e-06, -4.91052e-06),
    12: (50.0, -6.20415e-03, -4.61478e-04, 3.45645e-06, -4.3286e-06),
    13: (-15.401579, -5.73797e-04, -8.18676e-05, -4.06629e-07, 5.29741e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753259B2/embodiment-6")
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
