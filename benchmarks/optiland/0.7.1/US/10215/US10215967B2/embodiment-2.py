"""US10215967B2/embodiment-2: miniature camera lens, 5 elements, 2.992 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.992 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.28355142, 7.626, (2.001, 29.13)),  # 1
    (6.432837885, 6.878, None),
    (-22.13007388, 14.559, (2.002, 19.32)),
    (-21.40167373, 5.335, None),
    (INF, 2.398, None),  # 5: stop
    (8.216475952, 3.448, (1.497, 81.56)),
    (-17.28460176, 0.2, None),
    (5.643232228, 3.32, (1.497, 81.56)),
    (-7.804216348, 0.2, None),
    (-8.698915212, 1.39, (2.002, 19.32)),  # 10
    (15.15272318, 2.646, None),
    (INF, 1.0, (1.517, 64.135)),
    (INF, 0.972, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (-1.0001, 0.0, 0.0),
    2: (-1.0001, 0.0, 0.0),
    3: (-1.0, 7.051013e-03, 0.0),
    4: (-1.0, 2.111711e-04, 0.0),
    6: (-1.0, 3.167979e-04, 0.0),
    7: (-1.0, 1.692276e-04, 0.0),
    8: (-1.0, -1.968708e-04, 0.0),
    9: (-1.0, 1.601234e-03, 0.0),
    10: (-1.0, 3.571781e-04, 9.208944e-07),
    11: (-1.0, 8.994073e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215967B2/embodiment-2")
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
