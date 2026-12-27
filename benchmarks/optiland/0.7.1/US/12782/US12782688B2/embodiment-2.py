"""US12782688B2/embodiment-2: wide-angle lens, 9 elements, 6.18 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.18 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-201.4075, 0.95, (1.497, 81.6)),  # 1
    (5.1473, 2.283, None),
    (-21.0249, 1.218, (1.661, 20.3)),
    (100.0, 1.079, None),
    (INF, 0.339, None),  # 5: stop
    (66.6667, 0.95, (1.847, 23.8)),
    (-52.8744, 1.457, None),
    (-70.0919, 2.157, (1.729, 54.7)),
    (-9.434, -1.219, None),
    (INF, 3.071, None),  # 10
    (40.683, 2.464, (1.64, 60.2)),
    (-14.9379, 1.318, None),
    (22.3156, 4.481, (1.544, 56)),
    (-6.8163, 0.03, (1.485, 53.2)),
    (-6.8163, 0.963, (1.697, 16.3)),  # 15
    (164.037, 1.968, None),
    (9.8559, 2.269, (1.697, 16.3)),
    (10.3679, 1.0, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 1.313, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (31.1574, 6.131e-04, 2.689e-04, -9.516e-05, 1.747e-05, -1.722e-06, 8.489e-08, -1.551e-09),
    4: (90.0, 7.517e-04, 4.008e-04, -1.52e-04, 2.904e-05, -2.926e-06, 1.388e-07, -2.13e-09),
    13: (13.1944, -1.131e-04, 9.27e-06, -7.595e-07, 2.47e-08, -4.357e-10, 0.0, 0.0),
    14: (0.497908, 2.405e-03, -2.527e-04, 1.944e-05, -7.194e-07, 1.323e-08, -8.386e-11, 0.0),
    15: (0.497908, 2.405e-03, -2.527e-04, 1.944e-05, -7.194e-07, 1.323e-08, -8.386e-11, 0.0),
    16: (90.0, -6.731e-04, 1.215e-05, 3.295e-07, 2.387e-08, -1.833e-09, 2.047e-11, 0.0),
    17: (-11.4417, -1.84e-03, -3.652e-05, 1.02e-06, 6.996e-08, -1.391e-09, -3.622e-11, -3.075e-13),
    18: (-13.5967, -1.374e-03, -4.042e-05, 3.053e-06, -2.855e-08, -2.237e-09, 8.053e-11, -1.058e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782688B2/embodiment-2")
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
