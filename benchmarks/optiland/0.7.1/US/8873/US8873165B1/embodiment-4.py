"""US8873165B1/embodiment-4: miniature camera lens, 5 elements, 3.7 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.7 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.9, 0.5, (1.544, 55.9)),  # 1: stop
    (-7.41, 0.1, None),
    (6.95, 0.25, (1.632, 23.4)),
    (1.74, 0.29, None),
    (4.5, 0.49, (1.544, 55.9)),  # 5
    (-24.67, 0.49, None),
    (-2.13, 0.5, (1.535, 55.5)),
    (-0.99, 0.29, None),
    (-27.28, 0.57, (1.515, 57.2)),
    (1.26, 0.26, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.62, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-3.2, 4.04e-02, 1.59e-02, -6.61e-02, 6.56e-02, -2.71e-02, -4.97e-03, 0.0, 0.0),
    2: (-36.2, 5.58e-02, -2.51e-02, -1.37e-02, -1.06e-02, 5.12e-03, 3.52e-03, 0.0, 0.0),
    3: (14.5, -2.88e-02, 1.05e-01, -9.19e-02, -3.6e-02, 4.94e-02, -4.78e-04, 0.0, 0.0),
    4: (-7.72, 3.53e-02, 6.75e-02, -5.67e-02, -2.52e-03, 1.17e-02, 2.22e-03, 0.0, 0.0),
    5: (5.44, -8.01e-02, 1.77e-02, -3.32e-02, 4.88e-02, 1.19e-02, -1.28e-02, 0.0, 0.0),
    6: (40.0, -3.95e-02, -1.39e-02, -2.24e-02, -1.22e-02, 2.59e-02, 5.8e-04, 0.0, 0.0),
    7: (1.87, 6.37e-02, 1.99e-02, -2.27e-02, 1.94e-03, 5.01e-03, -3.65e-03, 3.29e-03, 0.0),
    8: (-3.13, -6.02e-02, 6.03e-02, -1.27e-02, 9.2e-04, 9.71e-04, -1.22e-04, -1.28e-04, 0.0),
    9: (50.0, -7.5e-02, 2.82e-03, 6.34e-03, 1.19e-04, -1.24e-03, 3.84e-05, 1.49e-04, -2.54e-05),
    10: (-7.51, -6.75e-02, 2.17e-02, -6.58e-03, 1.19e-03, -8.15e-05, -2.35e-05, 6.13e-06, -4.5e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8873165B1/embodiment-4")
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
