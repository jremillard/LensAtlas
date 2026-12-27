"""US8503112B2/embodiment-6: miniature camera lens, 4 elements, 4.15 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (3.7013, 0.625, (1.535, 56.3)),
    (-127.5138, 0.802, None),
    (-50.0, 0.338, (1.634, 23.8)),
    (5.2993, 0.141, None),  # 5
    (-20.438, 2.6, (1.535, 56.3)),
    (-1.24443, 0.07, None),
    (1.70706, 0.627, (1.633, 23.4)),
    (0.83235, 1.3, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.69729, -3.10426e-03, -1.13801e-03, -5.59346e-03, -3.25973e-04, -5.4389e-04, 0.0, 0.0),
    3: (43.0, -1.77131e-02, -2.18669e-02, 1.42787e-02, -1.17167e-02, 3.6676e-04, 0.0, 0.0),
    4: (43.0, -1.14398e-01, 3.1007e-02, -3.54368e-02, 9.27282e-03, -3.48922e-03, 0.0, 0.0),
    5: (-5.15069, -5.83971e-02, 1.54853e-02, -5.44477e-03, 7.42262e-04, 4.24129e-05, 0.0, 0.0),
    6: (43.0, 3.40725e-02, -4.30621e-02, 3.23436e-02, -1.51513e-02, 4.25721e-03, -6.44902e-04, 4.0568e-05),
    7: (-2.72266, -3.02934e-02, 1.43058e-03, 2.65565e-05, -1.09156e-04, 1.51511e-05, 4.39018e-07, 0.0),
    8: (-4.96185, -1.41509e-02, -1.45168e-03, 4.96091e-04, -1.71084e-05, -9.81991e-06, 1.54383e-06, -7.96244e-08),
    9: (-2.83005, -2.10876e-02, 2.02945e-03, 1.24823e-04, -9.09038e-05, 1.44428e-05, -1.05308e-06, 3.01432e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8503112B2/embodiment-6")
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
