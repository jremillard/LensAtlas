"""US11940597B2/embodiment-6: telephoto lens, 4 elements, 19.65 mm, f/3.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 19.65 / 3.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.948, 2.357, (1.544, 56)),  # 1
    (-13.279, 0.05, None),
    (-19.41, 1.346, (1.639, 23.5)),
    (14.576, 0.22, None),
    (INF, 6.096, None),  # 5: stop
    (9.369, 2.049, (1.686, 18.4)),
    (79.914, 3.83, None),
    (-38.844, 0.622, (1.704, 14)),
    (9.465, 4.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.676, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.59507, -8.8785e-06, 3.3324e-06, -1.7636e-06, -5.8212e-08, 6.7254e-08, -8.4833e-09, 3.3037e-10),
    2: (0.0, 2.6045e-04, 5.8615e-05, -3.5778e-05, 7.425e-06, -7.5316e-08, -1.17e-07, 8.5548e-09),
    3: (0.0, -1.673e-03, 1.319e-04, -1.0591e-05, -3.9711e-07, 1.0763e-06, -2.0899e-07, 1.18e-08),
    4: (-32.707, -7.7081e-04, -4.0313e-06, 4.1554e-05, -1.4088e-05, 2.6805e-06, -2.7661e-07, 1.1878e-08),
    6: (0.0, -7.304e-04, -8.0747e-06, 1.0747e-06, -5.6075e-07, 9.9569e-08, -8.7297e-09, 2.8394e-10),
    7: (0.0, -1.1632e-03, 4.4633e-06, -4.2799e-07, -4.1366e-07, 1.0149e-07, -1.0262e-08, 3.652e-10),
    8: (0.0, -1.6055e-02, 1.7845e-03, -1.6293e-04, 9.9086e-06, 1.8061e-07, -8.3706e-08, 4.0992e-09),
    9: (0.0, -1.5543e-02, 2.2583e-03, -2.8613e-04, 3.0567e-05, -2.3232e-06, 1.0464e-07, -2.0767e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11940597B2/embodiment-6")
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
