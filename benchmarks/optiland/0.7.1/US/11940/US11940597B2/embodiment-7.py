"""US11940597B2/embodiment-7: telephoto lens, 5 elements, 23.09 mm, f/4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 23.09 / 4.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.129, 8.0, (1.534, 56)),  # 1
    (INF, 0.2, None),
    (19.411, 1.671, (1.534, 56)),
    (-15.15, 0.05, None),
    (-28.667, 0.827, (1.634, 23.8)),  # 5
    (14.096, 0.184, None),
    (INF, 8.392, None),  # 7: stop
    (10.843, 2.222, (1.678, 17.6)),
    (79.914, 3.637, None),
    (-58.507, 0.619, (1.704, 14)),  # 10
    (9.588, 3.0, None),
    (INF, 0.21, (1.516, 64.2)),
    (INF, 0.555, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-2.8524, -1.7842e-05, 2.156e-07, -1.4869e-05, 4.6001e-06, -7.3799e-07, 5.9198e-08, -1.9946e-09),
    4: (0.0, 1.1673e-03, -8.3078e-04, 2.1616e-04, -8.2765e-06, -5.5607e-06, 8.9193e-07, -4.1872e-08),
    5: (0.0, -1.4985e-03, -5.4902e-04, 2.2378e-04, -2.0336e-05, -2.7154e-06, 5.7089e-07, -2.665e-08),
    6: (-43.351, -9.1057e-04, -4.1964e-05, 7.0557e-05, -2.2061e-05, 4.2236e-06, -4.9909e-07, 2.6751e-08),
    8: (0.0, -5.2375e-04, 1.3809e-05, -1.1965e-06, -1.2228e-07, 3.9502e-08, -3.3605e-09, 9.1404e-11),
    9: (0.0, -9.5231e-04, 3.6623e-05, -2.6363e-06, -2.7991e-07, 8.6377e-08, -7.3717e-09, 2.0717e-10),
    10: (0.0, -1.3183e-02, 1.4673e-03, -1.1231e-04, 6.2188e-07, 9.2207e-07, -8.6284e-08, 2.508e-09),
    11: (0.0, -1.3049e-02, 1.7879e-03, -2.0272e-04, 1.656e-05, -8.5939e-07, 2.4059e-08, -2.747e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11940597B2/embodiment-7")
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
