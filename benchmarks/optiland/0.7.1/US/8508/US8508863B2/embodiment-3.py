"""US8508863B2/embodiment-3: miniature camera lens, 4 elements, 4.44 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.44 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.07, None),  # 1: stop
    (9.1274, 1.037, (1.544, 55.9)),
    (-3.6294, 0.682, None),
    (-4.6334, 0.456, (1.634, 23.8)),
    (22.6219, 0.395, None),  # 5
    (-4.6098, 1.666, (1.544, 55.9)),
    (-1.32617, 0.05, None),
    (1.27892, 0.481, (1.634, 23.8)),
    (0.7866, 1.4, None),
    (INF, 0.7, (1.516, 64.1)),  # 10
    (INF, 0.683, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.34803e-02, -7.80407e-03, 1.35116e-04, -2.31293e-03, 5.51024e-06, 0.0, 0.0),
    3: (3.28429, -2.52931e-02, -4.93669e-03, 3.8309e-03, -1.27524e-03, 3.66454e-05, 0.0, 0.0),
    4: (0.209348, -7.67399e-02, 9.87266e-03, 5.27745e-03, -1.40575e-03, 1.226e-04, 0.0, 0.0),
    5: (-1.0, -4.10318e-02, 1.14777e-02, -1.37308e-03, -1.715e-04, 3.38734e-05, 0.0, 0.0),
    6: (-2.32351, 4.6578e-02, -4.93054e-02, 3.42028e-02, -1.56986e-02, 4.32517e-03, -6.5322e-04, 4.15254e-05),
    7: (-3.13001, -2.80948e-02, 1.19639e-03, 5.12918e-04, -1.1106e-04, -1.51884e-06, 2.13851e-06, 0.0),
    8: (-3.20157, -1.15387e-02, -1.10699e-04, 1.87186e-04, -6.68647e-06, -8.57188e-06, 1.64471e-06, -9.77764e-08),
    9: (-2.70847, -1.42644e-02, 8.21676e-04, 1.74293e-04, -7.88799e-05, 1.29655e-05, -1.02611e-06, 3.03722e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8508863B2/embodiment-3")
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
