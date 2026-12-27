"""US12321037B2/embodiment-5: wide-angle lens, 5 elements, 0.96 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.96 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.0, 1.25, (1.773, 49.62)),  # 1
    (3.285, 2.003, None),
    (13.31, 0.75, (1.545, 56)),
    (1.662, 1.465, None),
    (-50.0, 2.8, (1.661, 20.37)),  # 5
    (-4.17, 2.462, None),
    (INF, 0.5, None),  # 7: stop
    (3.11, 1.804, (1.589, 61.15)),
    (-1.638, 0.1, None),
    (-1.873, 1.365, (1.661, 20.37)),  # 10
    (-3.905, 0.4, None),
    (INF, 0.4, (1.523, 55)),
    (INF, 1.075, None),
    (INF, 0.4, (1.523, 55)),
    (INF, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (10.8, -1.2e-03, -5.74e-04, 3.82e-05, -1.11e-06),
    4: (-0.687, -2.39e-02, 3.47e-04, -5.19e-04, 4.64e-05),
    5: (99.9, -1.33e-02, 2.15e-03, -3.67e-04, 3.15e-05),
    6: (-0.0143, -1.06e-03, 8.34e-04, -1.1e-04, 7.82e-06),
    8: (0.0, -6.27e-03, -7.86e-03, 0.0, 0.0),
    9: (0.0, 8.93e-03, 2.29e-02, 0.0, 0.0),
    10: (0.167, -1.25e-02, 2.74e-02, 1.39e-02, -4.95e-03),
    11: (0.0, 1.19e-02, 3.81e-03, 2.37e-03, 4.62e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12321037B2/embodiment-5")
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
