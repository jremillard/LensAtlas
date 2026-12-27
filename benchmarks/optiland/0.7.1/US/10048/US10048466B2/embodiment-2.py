"""US10048466B2/embodiment-2: wide-angle lens, 6 elements, 2.46 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.46 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-63.654, 1.63, (1.729, 54.5)),  # 1
    (3.674, 4.841, None),
    (-46.117, 2.373, (1.634, 23.8)),
    (21.681, 0.1, None),
    (6.513, 4.0, (1.847, 23.8)),  # 5
    (6.093, 0.143, None),
    (INF, 0.1, None),  # 7: stop
    (6.291, 2.273, (1.754, 52.3)),
    (-11.24, 0.1, None),
    (4.871, 3.147, (1.62, 60.3)),  # 10
    (-4.953, 0.114, None),
    (-5.253, 0.6, (1.66, 20.4)),
    (15.034, 1.23, None),
    (INF, 0.85, (1.517, 64.2)),
    (INF, 1.61, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-20.0, 3.5315e-04, -2.1072e-06, 0.0),
    2: (0.027145, -8.2479e-04, -2.297e-05, 0.0),
    3: (10.0, -7.5376e-04, 1.571e-05, -9.9717e-06),
    4: (-20.0, 1.1516e-03, 3.4379e-05, 1.2408e-05),
    12: (2.0434, -2.1845e-03, 3.6623e-04, 0.0),
    13: (-9.6758, 2.4897e-03, 4.2348e-04, -8.4241e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10048466B2/embodiment-2")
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
