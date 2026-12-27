"""US10698178B2/embodiment-2: telephoto lens, 6 elements, 14.01 mm, f/3.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 14.01 / 3.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.553, 0.5, (1.534, 55.9)),  # 1
    (-6.773, 0.03, None),
    (INF, -0.01, None),
    (2.868, 2.077, (1.534, 55.9)),
    (12.869, 0.24, None),  # 5
    (11.999, 0.25, (1.688, 18.7)),
    (3.388, 0.475, None),
    (35.559, 0.407, (1.642, 22.5)),
    (-27.586, -0.069, None),
    (INF, 0.892, None),  # 10: stop
    (-13.739, 1.205, (1.688, 18.7)),
    (-6.763, 0.524, None),
    (-5.264, 0.3, (1.544, 56)),
    (43.491, 0.64, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 5.038, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (6.0368, 4.1762e-03, -1.9336e-03, 3.0233e-04, -2.2856e-05, 6.799e-07, 0.0, 0.0),
    2: (3.2777, 1.9853e-03, -7.4822e-04, -1.3495e-05, 1.3122e-05, -1.0958e-06, 0.0, 0.0),
    4: (0.32124, -3.7058e-03, 9.1399e-04, -8.0919e-05, -8.6395e-06, 1.6596e-06, 0.0, 0.0),
    5: (-9.6788, 7.1581e-03, -6.1212e-03, 5.0335e-03, -1.4694e-03, 2.1858e-04, 0.0, 0.0),
    6: (-26.053, -1.8415e-02, 1.3186e-02, -8.7828e-03, 2.6964e-03, -3.6691e-04, 1.626e-05, 0.0),
    7: (2.489, -4.3033e-02, 2.7295e-02, -1.0806e-02, 2.5548e-03, -3.9365e-04, 0.0, 0.0),
    8: (90.0, 1.0059e-02, -4.9791e-02, 4.6678e-02, -2.1155e-02, 5.0425e-03, -5.3827e-04, 0.0),
    9: (0.0, 4.1299e-02, -8.4824e-02, 5.4835e-02, -2.1076e-02, 4.5902e-03, -4.5523e-04, 0.0),
    11: (25.442, 4.8591e-02, -6.4021e-02, 3.9066e-02, -2.0664e-02, 9.7452e-03, -2.8942e-03, 3.6741e-04),
    12: (-11.27, 3.4657e-02, -5.1109e-02, 2.8446e-02, -8.8455e-03, 2.2251e-03, -6.1678e-04, 9.2782e-05),
    13: (-4.3612, -2.0648e-02, -5.873e-02, 6.3775e-02, -3.0633e-02, 8.1045e-03, -1.4118e-03, 1.474e-04),
    14: (-48.341, -3.5019e-02, -1.4882e-02, 3.1407e-02, -1.8284e-02, 5.1145e-03, -6.8587e-04, 3.3317e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698178B2/embodiment-2")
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
