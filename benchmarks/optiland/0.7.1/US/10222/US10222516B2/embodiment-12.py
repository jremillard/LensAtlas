"""US10222516B2/embodiment-12: miniature camera lens, 5 elements, 3.21 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.21 / 2.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.204, None),  # 1: stop
    (1.24, 0.397, (1.544, 56)),
    (6.319, 0.058, None),
    (8.006, 0.205, (1.66, 20.4)),
    (2.902, 0.316, None),  # 5
    (-45.91, 0.22, (1.584, 28.2)),
    (19.22, 0.459, None),
    (-151.755, 0.454, (1.544, 56)),
    (-1.111, 0.379, None),
    (-4.014, 0.27, (1.535, 55.8)),  # 10
    (1.241, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.364076, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1892, 5.3844e-02, 3.9507e-02, 1.0139e-02, -1.2543e+00, 3.0469e+00, -2.9374e+00, 0.0),
    3: (-74.533, -2.2876e-01, 2.5833e-01, 9.2638e-01, -3.8637e+00, 4.2028e+00, -1.7636e+00, 0.0),
    4: (-35.502, -2.7687e-01, 1.0106e+00, -3.0991e-01, -1.5949e+00, 1.5374e+00, 0.0, 0.0),
    5: (-0.6839, -1.127e-01, 9.8473e-01, -1.5074e+00, 2.4607e+00, -1.7457e+00, 0.0, 0.0),
    6: (-99.0, -5.1592e-01, -7.6463e-02, 1.5587e+00, -5.357e+00, 1.1053e+01, -7.358e+00, 0.0),
    7: (20.0, -4.1502e-01, -2.1763e-02, 7.5187e-01, -2.1216e+00, 3.4616e+00, -1.7985e+00, 0.0),
    8: (-99.0, 8.1247e-02, -2.28e-03, -6.7899e-02, 5.5796e-02, -2.1596e-02, 3.1616e-03, 0.0),
    9: (-6.1922, -8.1004e-02, 3.7567e-01, -3.2979e-01, 1.4296e-01, -3.5043e-02, 4.6568e-03, -2.6576e-04),
    10: (-1.7372, -1.5573e-01, 8.8124e-02, -3.4093e-03, -7.8992e-03, 2.3075e-03, -2.5855e-04, 1.0377e-05),
    11: (-9.0461, -1.4612e-01, 9.1062e-02, -4.3716e-02, 1.4609e-02, -3.2094e-03, 3.9649e-04, -2.0122e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222516B2/embodiment-12")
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
