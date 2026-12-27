"""US9880396B2/embodiment-5: miniature camera lens, 6 elements, 3.21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (163.472, 5.063764, (1.565, 58)),  # 1
    (13.85726, 11.18694, None),
    (-30.9395, 3.348373, (1.565, 58)),
    (16.78187, 17.41978, None),
    (115.9159, 10.0, (1.607, 26.6)),  # 5
    (-30.8739, 27.77465, None),
    (INF, 1.860895, None),  # 7: stop
    (17.88891, 8.795275, (1.543, 56.5)),
    (-7.70938, 0.061822, None),
    (-7.67911, 7.762908, (1.65, 21.4)),  # 10
    (-22.9001, 3.358363, None),
    (9.77562, 9.945028, (1.565, 58)),
    (15.80543, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.901214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (18.087, -1.25233e-05, 2.60817e-08, -1.61205e-10, -1.66221e-12),
    2: (-0.075454, 5.20998e-07, 1.67132e-09, -4.15487e-12, -1.81087e-13),
    3: (-0.123015, -2.98445e-06, -3.05713e-08, -2.75427e-10, -2.08139e-12),
    4: (-0.073575, -1.94227e-07, 5.77196e-10, -7.49379e-12, -2.15792e-13),
    5: (-2.521768, 5.73538e-07, 3.16229e-09, -1.3028e-12, -1.02403e-13),
    6: (-0.132073, 0.0, 0.0, 0.0, 0.0),
    8: (-0.151446, -3.37768e-06, -3.86377e-07, 2.24792e-08, -7.97875e-10),
    9: (-0.029486, 8.49183e-06, 7.02672e-07, 3.71632e-08, 1.20833e-09),
    10: (-0.031902, 1.22801e-05, 6.5662e-07, 2.41645e-08, 1.47541e-09),
    11: (0.467324, -5.69254e-06, -1.69012e-07, 9.21197e-10, -1.88886e-11),
    12: (-0.033347, -6.68091e-06, -9.42207e-08, 4.18965e-09, -1.28836e-10),
    13: (4.489542, 3.1537e-04, 9.57986e-06, 3.21258e-07, 1.22436e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880396B2/embodiment-5")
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
