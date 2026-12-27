"""US8395853B2/table-4: camera lens, 5 elements, 2.96 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.96 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.219653, 1.0, (1.53, 55.8)),  # 1
    (1.338737, 3.777, None),
    (INF, 0.13, None),  # 3: stop
    (-25.459161, 0.907, (1.535, 56.3)),
    (-3.451279, 0.07, None),  # 5
    (3.974, 3.05, (1.729, 54.7)),
    (-3.974, 0.01, None),
    (-3.971, 0.4, (1.847, 23.8)),
    (5.96, 0.367, None),
    (3.283615, 1.548, (1.53, 55.8)),  # 10
    (30.129603, 0.9, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.3, None),
    (INF, 0.4, (1.516, 64.1)),
    (INF, 0.173, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.63631, 9.28772e-03, -1.44409e-03, 6.84836e-05, -3.59071e-06, 0.0),
    2: (-3.16471, 1.0622e-01, -2.57617e-02, 8.81116e-03, -9.45191e-04, -8.33269e-05),
    4: (-1.0, 3.95681e-03, 2.24058e-03, -3.71702e-04, 1.257e-04, 0.0),
    5: (-5.26661, -1.1268e-02, 3.78249e-03, -1.12571e-03, 2.73025e-04, 0.0),
    10: (-10.46205, 2.63974e-02, -3.92346e-03, 1.89535e-04, -2.88799e-05, 0.0),
    11: (-2.0, 2.31453e-02, 5.1478e-03, -1.57901e-03, 9.10225e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8395853B2/table-4")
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
