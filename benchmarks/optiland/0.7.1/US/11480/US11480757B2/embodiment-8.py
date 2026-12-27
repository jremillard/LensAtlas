"""US11480757B2/embodiment-8: telephoto lens, 3 elements, 28.21 mm, f/3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 28.21 / 3.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.79, 1.487, (1.566, 37.4)),  # 1
    (25.949, 0.077, None),
    (9.835, 1.214, (1.614, 26)),
    (3.96, 1.192, None),
    (25.413, 1.1, (1.804, 46.6)),  # 5
    (-40.0, -0.03, None),
    (INF, 5.0, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.775, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.89064, 1.0567e-04, -1.6828e-04, 2.984e-05, -2.3569e-06, 7.2014e-08, 3.4569e-10, -4.7557e-11),
    2: (0.0, -4.0621e-03, 1.1054e-03, -1.6501e-04, 1.5075e-05, -8.5628e-07, 2.7889e-08, -4.0131e-10),
    3: (0.0, -6.3178e-03, 1.6137e-03, -2.6694e-04, 2.6357e-05, -1.5405e-06, 4.9646e-08, -6.8319e-10),
    4: (0.0, -4.7849e-03, 4.8503e-04, -1.2656e-04, 1.7133e-05, -1.4293e-06, 6.6785e-08, -1.4529e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-8")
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
