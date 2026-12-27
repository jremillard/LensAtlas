"""US11442256B2/embodiment-6: camera lens, 5 elements, 14.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 14.01 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.559, None),  # 1: stop
    (3.06, 2.1, (1.545, 56.1)),
    (71.72, 0.166, None),
    (9.39, 0.3, (1.639, 23.5)),
    (2.726, 0.618, None),  # 5
    (7.005, 1.266, (1.544, 56)),
    (18.391, 0.125, None),
    (INF, 0.15, None),
    (-10.072, 0.79, (1.669, 19.4)),
    (-4.358, 0.057, None),  # 10
    (-9.432, 0.928, (1.559, 40.4)),
    (6.756, 0.64, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.57044, -1.5539e-03, -1.2602e-04, -8.0652e-05, 2.3159e-05, -2.5066e-06, 0.0, 0.0),
    3: (10.0, 1.1602e-02, -9.0853e-03, 8.3808e-03, -2.592e-03, 3.1497e-04, 0.0, 0.0),
    4: (17.385, -1.8813e-02, -6.1298e-03, 2.1748e-02, -1.345e-02, 3.3143e-03, -3.2407e-04, 0.0),
    5: (1.0147, -3.1823e-02, 5.255e-03, 2.2321e-02, -1.332e-02, 1.816e-03, 0.0, 0.0),
    6: (13.445, -1.4957e-02, 5.316e-04, 1.828e-02, -1.0988e-02, 2.9583e-03, -3.7127e-04, 0.0),
    7: (0.0, -2.6739e-02, -2.8222e-02, 6.391e-02, -4.4781e-02, 1.6115e-02, -2.4754e-03, 0.0),
    9: (18.451, 5.9375e-03, -4.7134e-02, 7.3023e-02, -4.9085e-02, 1.6746e-02, -2.4504e-03, -2.3443e-05),
    10: (-1.1596, 9.8345e-03, -9.1286e-02, 1.3874e-01, -1.0929e-01, 5.0454e-02, -1.2941e-02, 1.3904e-03),
    11: (19.75, -2.3743e-02, -8.7564e-02, 1.4627e-01, -1.1703e-01, 5.4758e-02, -1.4107e-02, 1.5213e-03),
    12: (-6.0971, -1.776e-02, 4.1786e-03, 9.1041e-04, -4.5952e-04, -1.2597e-04, 1.1426e-04, -1.9505e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11442256B2/embodiment-6")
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
