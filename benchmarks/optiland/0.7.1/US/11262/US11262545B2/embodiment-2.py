"""US11262545B2/embodiment-2: telephoto lens, 6 elements, 14.2 mm, f/3.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.2 / 3.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.463, 2.1, (1.55, 50)),  # 1
    (-100.0, 0.119, None),
    (9.891, 0.388, (1.693, 33.7)),
    (2.507, 0.053, None),
    (3.272, 0.776, (1.544, 56)),  # 5
    (-6.397, -0.071, None),
    (INF, 0.306, None),  # 7: stop
    (-4.863, 1.166, (1.583, 30.2)),
    (5.329, 0.429, None),
    (-5.942, 0.453, (1.705, 14)),  # 10
    (-3.86, 0.282, None),
    (-7.249, 0.3, (1.583, 30.2)),
    (-22.4, 0.64, None),
    (INF, 5.0, (1.517, 64.2)),
    (INF, 2.355, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.6748, -4.9193e-04, -2.5449e-04, 6.3957e-05, -1.315e-05, 1.0565e-06, 0.0, 0.0),
    2: (-90.0, 1.2521e-02, -2.8188e-03, 1.5727e-03, -5.2985e-04, 9.1252e-05, 0.0, 0.0),
    3: (25.378, -3.9301e-02, 1.9216e-02, -7.7735e-03, 1.7285e-03, -1.7229e-04, 0.0, 0.0),
    4: (0.91386, -6.3279e-02, 2.8024e-02, -1.2949e-02, 3.5668e-03, -4.9195e-04, 0.0, 0.0),
    5: (0.0, 1.0043e-03, -3.2206e-05, 1.0664e-04, 3.1013e-05, -2.5287e-05, 0.0, 0.0),
    6: (0.0, -1.3901e-03, -5.089e-04, 1.9759e-04, -9.6803e-05, -1.8337e-06, 0.0, 0.0),
    8: (-1.0, -6.8626e-03, 9.6165e-03, -1.151e-03, -4.9308e-04, 2.2479e-04, 0.0, 0.0),
    9: (8.8655, -4.774e-03, -4.6067e-03, 8.0885e-03, -3.7432e-03, -3.8217e-05, 0.0, 0.0),
    10: (12.107, 3.2953e-02, -5.4513e-02, 4.389e-02, -1.8197e-02, 2.8682e-03, -1.6885e-04, 0.0),
    11: (-1.0, 3.9942e-02, -7.8487e-02, 6.1384e-02, -2.5647e-02, 4.5507e-03, -1.6745e-04, 0.0),
    12: (15.383, -1.4043e-02, -7.4269e-02, 6.9198e-02, -2.9374e-02, 5.0408e-03, -4.1676e-04, 9.1399e-05),
    13: (-90.0, -4.0391e-02, -1.666e-02, 1.7882e-02, -4.2647e-03, -2.0957e-03, 1.1998e-03, -1.6244e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262545B2/embodiment-2")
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
