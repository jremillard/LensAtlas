"""US12321037B2/embodiment-1: wide-angle lens, 5 elements, 0.965 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.965 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.0, 1.25, (1.773, 49.62)),  # 1
    (3.28, 2.406, None),
    (-45.0, 0.8, (1.545, 56)),
    (1.363, 0.877, None),
    (4.109, 3.5, (1.661, 20.37)),  # 5
    (-10.41, 1.528, None),
    (INF, 0.65, None),  # 7: stop
    (2.269, 1.764, (1.545, 56)),
    (-1.535, 0.07, None),
    (-1.748, 1.654, (1.661, 20.37)),  # 10
    (-3.425, 0.4, None),
    (INF, 0.4, (1.523, 55)),
    (INF, 1.075, None),
    (INF, 0.4, (1.523, 55)),
    (INF, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.72e-04, -4.6e-04, 2.53e-05, -2.04e-09),
    4: (-0.79, -3.98e-02, 9.05e-03, -2.37e-03, 1.59e-04),
    5: (1.81, -1.4e-02, 4.6e-03, -7.6e-04, -6.05e-06),
    6: (29.3, 3.96e-03, 4.1e-03, -1.44e-03, 3.06e-04),
    8: (0.0, -1.81e-03, 1.64e-03, 0.0, 0.0),
    9: (0.0, 5.13e-02, 1.83e-02, 0.0, 0.0),
    10: (0.329, 7.34e-03, 1.64e-02, 7.78e-03, -3.03e-03),
    11: (0.0, 4.54e-03, 3.96e-03, 7.45e-04, 2.89e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12321037B2/embodiment-1")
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
