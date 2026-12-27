"""US9316809B2/embodiment-6: miniature camera lens, 4 elements, 2.76 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.76 / 2.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.092, None),  # 1: stop
    (1.471, 0.702, (1.544, 55.9)),
    (-2.971, 0.177, None),
    (-0.908, 0.313, (1.634, 23.8)),
    (-1.216, 0.177, None),  # 5
    (-29.023, 0.488, (1.634, 23.8)),
    (5.538, 0.27, None),
    (1.132, 0.423, (1.634, 23.8)),
    (0.949, 0.352, None),
    (INF, 0.175, (1.517, 64.2)),  # 10
    (INF, 0.426, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1469, 7.6232e-03, 6.3164e-03, -9.9391e-01, 2.0407e+00, -1.543e+00, -3.9444e+00, 3.1711e+00),
    3: (-0.31147, -2.8418e-01, -4.6027e-01, 1.5656e+00, -4.3983e+00, 1.0518e+01, -1.3716e+01, 6.1682e+00),
    4: (-3.8912, -5.8294e-02, -6.356e-01, 3.9581e+00, -8.2983e+00, 1.2095e+01, -1.1461e+01, 4.734e+00),
    5: (-13.183, 2.9955e-01, -7.1941e-01, 1.8788e+00, -7.6061e-01, -3.342e+00, 5.575e+00, -2.4866e+00),
    6: (-1.0, 8.7921e-01, -3.4288e+00, 8.0027e+00, -1.2385e+01, 1.0981e+01, -4.6026e+00, 3.3332e-01),
    7: (-1.0, 1.4987e-01, -3.3043e-01, 4.1729e-01, -4.1011e-01, 2.5678e-01, -8.7975e-02, 1.2457e-02),
    8: (-5.7896, -1.8825e-01, 2.2171e-02, 4.9551e-02, -2.4388e-02, 3.7549e-03, 9.9793e-05, -5.6978e-05),
    9: (-4.7966, -1.4835e-01, 3.5623e-02, 1.0679e-02, -1.5763e-02, 6.0143e-03, -8.7215e-04, 3.4841e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316809B2/embodiment-6")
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
