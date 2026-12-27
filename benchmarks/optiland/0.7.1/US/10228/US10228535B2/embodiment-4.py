"""US10228535B2/embodiment-4: wide-angle lens, 6 elements, 1.9 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.9 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.253, 0.8, (1.818, 23.8)),  # 1
    (2.428, 1.842, None),
    (-16.317, 2.266, (1.509, 64.2)),
    (6.324, 0.472, None),
    (32.577, 0.909, (1.618, 23.5)),  # 5
    (27.311, 0.691, None),
    (10.227, 1.998, (1.818, 23.8)),
    (-3.825, -0.006, None),
    (INF, 2.162, None),  # 9: stop
    (8.297, 2.152, (1.818, 23.8)),  # 10
    (-7.723, 0.313, None),
    (-3.62, 0.6, (1.818, 23.8)),
    (-7.233, 0.5, None),
    (INF, 0.4, (1.509, 64.2)),
    (INF, 0.901, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (29.986, 2.3805e-03, 3.6523e-04, -2.2083e-04, -2.704e-05, 5.9511e-19, -5.0706e-21, -8.4709e-23),
    6: (30.0, 1.3743e-02, 1.3247e-03, -5.6953e-05, -3.2601e-05, -5.3066e-19, 9.1345e-21, 6.7187e-23),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228535B2/embodiment-4")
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
