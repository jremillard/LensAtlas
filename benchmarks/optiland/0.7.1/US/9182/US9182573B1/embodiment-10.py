"""US9182573B1/embodiment-10: miniature camera lens, 5 elements, 2.98 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.98 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.061, 0.41, (1.533, 55.7)),  # 1: stop
    (6.375, 0.22, None),
    (2.241, 0.2, (1.65, 21.4)),
    (1.677, 0.15, None),
    (9.642, 0.82, (1.533, 55.7)),  # 5
    (-1.834, 0.34, None),
    (-0.635, 0.25, (1.65, 21.4)),
    (-0.794, 0.03, None),
    (1.539, 0.88, (1.544, 55.9)),
    (1.124, 0.39, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.166, 1.3168e-01, -1.1177e-01, 1.2228e-01, -2.3627e-01, 3.0096e-01, -1.8051e-01, 0.0),
    2: (40.0, -1.1772e-01, 5.9333e-02, -8.9897e-02, -4.1263e-02, 5.687e-02, -4.4115e-03, -6.436e-02),
    3: (3.4692, -3.9426e-01, 8.0504e-02, 4.6706e-02, -5.2815e-01, 7.054e-01, -4.1051e-01, 0.0),
    4: (-0.11098, -3.1994e-01, 1.6061e-01, -1.1711e-01, 2.6465e-02, -1.1824e-02, 5.5165e-03, 0.0),
    5: (-39.874, -5.7376e-02, -2.2069e-02, 4.7207e-02, -1.2741e-01, 1.1338e-01, -2.7995e-02, 0.0),
    6: (0.10409, -1.3905e-01, 1.2381e-01, -2.3656e-01, 3.1511e-01, -2.0042e-01, 4.9193e-02, 0.0),
    7: (-2.7272, -1.0679e-01, 2.1673e-03, 1.3252e-01, -1.4342e-02, -6.1498e-02, 2.0604e-02, 0.0),
    8: (-1.2439, 2.3244e-01, -2.0162e-01, 1.0853e-01, 3.7917e-02, -5.8351e-02, 1.5217e-02, 0.0),
    9: (-12.243, -7.0023e-02, -7.5883e-02, 7.9464e-02, -4.8217e-02, 1.6192e-02, -2.4073e-03, 0.0),
    10: (-5.7008, -3.1799e-02, -5.3885e-03, 5.4144e-03, -1.8049e-03, 2.6917e-04, -1.6033e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182573B1/embodiment-10")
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
