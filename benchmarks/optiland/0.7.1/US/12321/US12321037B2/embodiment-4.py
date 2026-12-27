"""US12321037B2/embodiment-4: wide-angle lens, 5 elements, 0.952 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.952 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.0, 1.25, (1.773, 49.62)),  # 1
    (3.29, 2.085, None),
    (16.94, 0.75, (1.545, 56)),
    (1.68, 1.495, None),
    (-50.0, 2.8, (1.661, 20.37)),  # 5
    (-4.1, 2.481, None),
    (INF, 0.5, None),  # 7: stop
    (2.656, 1.737, (1.545, 56)),
    (-1.612, 0.1, None),
    (-1.809, 1.302, (1.661, 20.37)),  # 10
    (-3.629, 0.4, None),
    (INF, 0.4, (1.523, 55)),
    (INF, 1.075, None),
    (INF, 0.4, (1.523, 55)),
    (INF, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (13.5, -7.16e-04, -5.95e-04, 3.74e-05, -9.64e-07),
    4: (-0.696, -2.47e-02, 3.41e-04, -5.06e-04, 5.02e-05),
    5: (45.1, -1.33e-02, 2.19e-03, -3.59e-04, 3.33e-05),
    6: (-0.0966, -6.79e-04, 8.2e-04, -1.03e-04, 7.94e-06),
    8: (0.0, -3.4e-03, -6.73e-03, 0.0, 0.0),
    9: (0.0, 1.15e-02, 2.42e-02, 0.0, 0.0),
    10: (0.217, -1.29e-02, 2.81e-02, 1.52e-02, -5.19e-03),
    11: (0.0, 1.32e-02, 4.91e-03, 2.49e-03, 5.69e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12321037B2/embodiment-4")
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
