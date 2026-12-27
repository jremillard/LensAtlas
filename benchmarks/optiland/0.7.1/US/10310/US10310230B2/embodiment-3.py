"""US10310230B2/embodiment-3: camera lens, 5 elements, 12.02 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 12.02 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1: stop
    (4.447, 2.313, (1.545, 56.1)),
    (-4.542, 0.133, None),
    (-3.078, 0.319, (1.614, 26)),
    (9.38, 0.753, None),  # 5
    (3.154, 0.521, (1.661, 20.3)),
    (3.493, 0.411, None),
    (INF, -0.302, None),
    (3.896, 2.021, (1.661, 20.3)),
    (6.845, 0.692, None),  # 10
    (21.391, 0.527, (1.614, 26)),
    (6.385, 1.26, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.44904, -2.0358e-03, 5.4692e-04, -2.9099e-04, 4.3871e-05, -3.4661e-06, 0.0, 0.0),
    3: (-5.0937, 6.8739e-03, 8.4206e-03, -1.352e-02, 6.5673e-03, -1.4656e-03, 1.2745e-04, 0.0),
    4: (-1.4138, 3.5805e-02, -1.1393e-02, 7.1525e-04, 5.2601e-04, 2.0522e-04, -1.7602e-04, 2.6667e-05),
    5: (-7.3577, -7.4171e-03, -1.1385e-02, 1.7288e-02, -1.0014e-02, 3.789e-03, -8.8112e-04, 8.7887e-05),
    6: (-5.828, -3.6601e-02, 3.8313e-03, 6.6344e-03, -1.7254e-03, 8.7748e-05, 5.2552e-06, 0.0),
    7: (0.10852, -8.8133e-02, 9.5457e-02, -6.4486e-02, 2.4605e-02, -4.6156e-03, 3.152e-04, 0.0),
    9: (1.6207, -4.2794e-02, 8.3301e-02, -6.4126e-02, 2.4127e-02, -4.566e-03, 3.3476e-04, 0.0),
    10: (2.9713, -5.2242e-03, 2.208e-02, -1.2583e-02, 3.9802e-03, -8.1223e-04, 1.1872e-04, 0.0),
    11: (20.338, -7.8742e-02, 3.2145e-02, -9.6992e-03, 1.4132e-03, 4.9716e-05, 0.0, 0.0),
    12: (8.7578, -6.9565e-02, 2.4847e-02, -8.6343e-03, 1.8061e-03, -1.744e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310230B2/embodiment-3")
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
