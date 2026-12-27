"""US9001434B2/embodiment-8: miniature camera lens, 6 elements, 9.41 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.41 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.646, 1.529, (1.587, 59.5)),  # 1
    (24.048, 0.059, None),
    (INF, 0.857, None),  # 3: stop
    (10.778, 0.4, (1.64, 23.3)),
    (6.006, 0.343, None),  # 5
    (18.735, 1.866, (1.535, 55.7)),
    (-5.903, 0.656, None),
    (-1.693, 0.79, (1.64, 23.3)),
    (-2.652, 0.156, None),
    (4.603, 1.578, (1.535, 55.7)),  # 10
    (INF, 0.892, None),
    (-13.87, 2.374, (1.544, 55.9)),
    (8.12, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.9, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.32504, 6.8875e-06, 0.0, 0.0, 0.0, 0.0, 0.0, -7.4977e-10),
    2: (-42.514, -1.2393e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 0.0, -1.6378e-05, -4.8234e-06, 3.6809e-06, -2.4174e-08, -1.2473e-08, 0.0),
    4: (-43.05, -6.6525e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.8936, -1.1454e-02, 0.0, 0.0, -1.4269e-06, -1.1517e-05, 0.0, 0.0),
    6: (3.9145, -3.1021e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0595, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-3.743, -5.5142e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-4.244, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-11.568, -3.2984e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, -3.4041e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (1.7389, -1.9452e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-1.18093, -3.3709e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001434B2/embodiment-8")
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
