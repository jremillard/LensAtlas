"""US10816757B2/embodiment-3: camera lens, 5 elements, 4.86 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 5
EPD = 4.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.25290317, 0.6, (1.66672, 48.4005)),  # 1
    (3.288228207, 2.73, None),
    (6.911075634, 1.844, (1.788, 47.4726)),
    (-26.33326815, -0.05, None),
    (INF, 2.993, None),  # 5: stop
    (-7.963433956, 0.913, (1.5112, 56.7745)),
    (-3.833597762, 0.05, None),
    (5.973103164, 4.3, (1.66672, 48.4005)),
    (-3.3986229, 0.002, None),
    (-3.3986229, 0.805, (1.92285, 18.8915)),  # 10
    (11.9047619, 0.6, None),
    (INF, 0.61, (1.517, 23.89)),
    (INF, 0.773, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-9.543304, -2.236423e-03, -1.821251e-03, 9.915869e-04, -2.513134e-04, 1.591844e-05, 2.579094e-06, -3.361716e-07),
    7: (-1.1571941, 2.502012e-03, -2.178397e-03, 1.104085e-03, -2.795099e-04, 3.045933e-05, -8.023697e-07, -6.363948e-08),
    8: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10816757B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
