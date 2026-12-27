"""US10012819B2/embodiment-7: miniature camera lens, 6 elements, 7.391 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.391 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.37, None),  # 1: stop
    (3.668233418, 0.909, (1.545, 55.96)),
    (12.21138019, 0.0, None),
    (INF, 0.292, None),
    (14.45509471, 0.35, (1.661, 20.36)),  # 5
    (7.187304683, 0.475, None),
    (-45.7116702, 0.508, (1.545, 55.96)),
    (-59.37236453, 0.143, None),
    (2.62553064, 0.48, (1.545, 55.96)),
    (3.2055311, 1.207, None),  # 10
    (-4.042950088, 0.954, (1.545, 55.96)),
    (-2.095955047, 0.895, None),
    (5.602417114, 0.849, (1.661, 20.36)),
    (2.136909045, 0.718, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-5.506189, 9.372371e-03, -1.111386e-03, -1.659821e-03, 9.680109e-04, -3.593863e-04, 7.078858e-05, -6.756041e-06, 2.215289e-07),
    3: (0.0, -1.720638e-02, -2.821378e-03, 1.449202e-03, -5.300665e-05, -1.094682e-04, 2.546218e-05, -1.594732e-06, -5.078376e-08),
    5: (0.0, -1.859125e-02, -3.851013e-03, 6.586726e-03, -1.034559e-03, -4.621778e-04, 2.198144e-04, -3.590621e-05, 2.167873e-06),
    6: (7.250837, -4.843543e-03, -7.145534e-03, 8.330829e-03, -2.960268e-03, 5.994808e-04, -9.357588e-05, 1.206168e-05, -8.347677e-07),
    7: (0.0, 3.561135e-02, -2.059623e-02, 8.775078e-03, -3.36745e-03, 1.088823e-03, -2.547886e-04, 3.560895e-05, -2.079565e-06),
    8: (0.0, -3.781664e-03, 1.111056e-02, -9.680625e-03, 4.650627e-03, -1.518964e-03, 3.259183e-04, -4.112425e-05, 2.329257e-06),
    9: (-1.86349, -4.200168e-02, 2.009544e-02, -8.654174e-03, 2.555859e-03, -5.198862e-04, 6.756753e-05, -5.005845e-06, 1.563315e-07),
    10: (0.0, -2.458624e-02, 2.928897e-03, -1.95454e-04, -1.940835e-04, 6.364841e-05, -9.287694e-06, 6.714256e-07, -1.983777e-08),
    11: (-0.1106524, 5.398339e-03, -1.817191e-03, 1.354969e-04, 1.801184e-04, -4.581023e-05, 4.255541e-06, -1.554133e-07, 1.335533e-09),
    12: (-1.737564, 1.998154e-04, 1.61465e-03, -1.640958e-03, 5.741665e-04, -8.936767e-05, 7.167278e-06, -2.940511e-07, 4.95647e-09),
    13: (-89.86148, -6.732578e-03, 1.923088e-04, 5.909428e-05, -9.184979e-06, 6.455971e-07, -2.478088e-08, 5.016794e-10, -4.211382e-12),
    14: (-7.640478, -6.014721e-03, 4.449866e-04, -2.371768e-05, 6.846964e-07, -6.40328e-09, -2.290071e-10, 8.522783e-12, -8.902107e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012819B2/embodiment-7")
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
