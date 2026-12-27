"""US9989739B2/table-4: camera lens, 7 elements, 3.491 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.491 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (105.77466, 9.58, (1.497, 81.61)),  # 1
    (12.11435518, 7.742, None),
    (-70.65413744, 2.708, (1.497, 81.61)),
    (7.434004523, 7.852, None),
    (56.07965209, 16.902, (1.565, 58)),  # 5
    (-9.332657402, -1.348, None),
    (INF, 1.398, None),  # 7: stop
    (9.088711127, 7.126, (1.497, 81.61)),
    (-20.68047362, 0.087, None),
    (29.19569482, 1.078, (1.65, 21.4)),  # 10
    (4.877550495, 1.209, None),
    (8.93068353, 3.657, (1.497, 81.61)),
    (-14.584666, 0.798, None),
    (27.97531686, 2.315, (1.65, 21.4)),
    (22.45260241, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.188, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-30.25326, -3.786096e-05, 1.177966e-06, -2.313949e-08, 5.969896e-10),
    6: (-3.20995, -1.886768e-04, 2.376604e-06, -3.547286e-08, 3.904922e-10),
    10: (-39.92218, -7.077328e-04, 1.045076e-06, 7.441971e-08, -1.937058e-09),
    11: (-1.116992, -7.151374e-04, -1.74849e-07, 4.489756e-07, -1.624121e-08),
    14: (33.02401, -1.30045e-03, -3.580369e-05, 5.810344e-08, -9.222662e-08),
    15: (-12.94042, -8.060898e-04, -5.180706e-05, -3.1549e-07, 3.187696e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989739B2/table-4")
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
