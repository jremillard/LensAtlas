"""US12782688B2/embodiment-1: wide-angle lens, 9 elements, 6.41 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.41 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-134.2375, 0.95, (1.5, 66.1)),  # 1
    (5.1205, 2.146, None),
    (-23.3097, 1.427, (1.66, 20.4)),
    (-38.8278, 0.7, None),
    (INF, 1.258, None),  # 5: stop
    (-35.441, 1.315, (1.805, 25.5)),
    (-58.0384, 0.352, None),
    (151.9651, 2.031, (1.788, 47.5)),
    (-9.434, -1.24, None),
    (INF, 3.309, None),  # 10
    (94.7071, 3.87, (1.678, 55.5)),
    (-14.6382, 0.537, None),
    (22.4716, 4.624, (1.544, 56)),
    (-7.0236, 0.03, (1.485, 53.2)),
    (-7.0236, 0.901, (1.697, 16.3)),  # 15
    (-166.2464, 2.146, None),
    (11.5068, 2.266, (1.697, 16.3)),
    (9.8199, 1.0, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 1.29, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (42.1166, 9.448e-05, 2.928e-04, -9.395e-05, 1.729e-05, -1.716e-06, 8.544e-08, -1.551e-09),
    4: (-90.0, -7.034e-05, 4.801e-04, -1.652e-04, 3.06e-05, -2.998e-06, 1.388e-07, -2.13e-09),
    13: (12.3135, -1.772e-04, 1.012e-05, -8.469e-07, 2.672e-08, -4.099e-10, 0.0, 0.0),
    14: (0.423818, 2.381e-03, -2.669e-04, 1.964e-05, -7.136e-07, 1.313e-08, -9.194e-11, 0.0),
    15: (0.423818, 2.381e-03, -2.669e-04, 1.964e-05, -7.136e-07, 1.313e-08, -9.194e-11, 0.0),
    16: (-90.0, -6.194e-04, 5.907e-06, 1.987e-07, 2.791e-08, -1.635e-09, 1.972e-11, 0.0),
    17: (-24.3097, -1.641e-03, -3.674e-05, 1.198e-06, 7.413e-08, -1.498e-09, -5.52e-11, 7.364e-13),
    18: (-19.101, -1.052e-03, -3.874e-05, 2.776e-06, -2.544e-08, -1.833e-09, 7.696e-11, -1.214e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782688B2/embodiment-1")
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
