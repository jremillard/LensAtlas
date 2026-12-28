"""US8570667B2/table-19: miniature camera lens, 3 elements, 3.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.18, None),  # 1: stop
    (-23.5705, 1.054, (1.535, 56.3)),
    (-1.41279, 0.799, None),
    (-0.51122, 0.358, (1.634, 23.8)),
    (-0.9219, 0.297, None),  # 5
    (2.69491, 0.878, (1.535, 56.3)),
    (-7.4133, 1.3, None),
    (INF, 0.6, (1.517, 64.2)),
    (INF, 1.082, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -7.89563e-02, -6.86485e-02, 1.70711e-02, 1.19154e-02, -1.82185e-01, 1.14336e-01, 0.0),
    3: (-0.509043, -4.54989e-02, -9.16921e-03, -6.81678e-03, 1.33255e-02, -7.60595e-03, 8.94361e-04, 2.27494e-04),
    4: (-1.59522, 7.08526e-03, 5.7029e-02, -7.07734e-03, 2.20059e-03, -1.30507e-03, 6.48371e-05, 0.0),
    5: (-2.76113, -9.22264e-03, 2.58584e-02, -4.60328e-03, -1.11016e-03, 2.62634e-04, 1.34004e-04, 0.0),
    6: (-8.54483, -8.30574e-03, 4.59439e-03, -1.67776e-03, 7.37078e-05, -4.45318e-06, -2.43998e-06, 0.0),
    7: (-1.0, 2.64027e-02, -1.03159e-03, -5.67072e-04, -1.54102e-04, 4.01086e-05, -2.36138e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8570667B2/table-19")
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
