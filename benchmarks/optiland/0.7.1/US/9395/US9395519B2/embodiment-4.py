"""US9395519B2/embodiment-4: miniature camera lens, 6 elements, 4.94 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.94 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.357, None),  # 1: stop
    (1.977, 0.456, (1.544, 55.9)),
    (3.178, 0.161, None),
    (3.306, 0.51, (1.544, 55.9)),
    (-10.308, 0.052, None),  # 5
    (-22.625, 0.313, (1.639, 23.5)),
    (3.626, 0.375, None),
    (9.179, 0.648, (1.639, 23.5)),
    (10.296, 0.541, None),
    (7.234, 1.054, (1.544, 55.9)),  # 10
    (-1.301, 0.091, None),
    (-4.435, 0.44, (1.544, 55.9)),
    (1.167, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.511, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.15659, -1.5339e-02, -2.0336e-03, -3.8295e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0804, -7.4793e-02, -6.9664e-03, 1.528e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-34.756, 4.1811e-03, -1.63e-01, 1.6631e-01, -5.9939e-02, 6.193e-03, 0.0, 0.0),
    5: (-10.122, -1.087e-01, 1.2085e-01, -9.7651e-02, 3.8683e-02, -7.3032e-03, 0.0, 0.0),
    6: (-88.508, -4.8686e-02, 1.9409e-01, -2.4427e-01, 1.2681e-01, -2.613e-02, 1.5635e-03, 0.0),
    7: (5.4357, -2.3833e-02, 9.8953e-02, -1.5385e-01, 1.0265e-01, -3.2866e-02, 4.9648e-03, 0.0),
    8: (-1.989, -7.4565e-02, 4.2138e-02, -1.3436e-02, 1.3858e-03, 0.0, 0.0, 0.0),
    9: (-39.939, -6.9569e-02, 2.4262e-02, -8.0066e-03, 4.0015e-03, -7.4029e-04, 0.0, 0.0),
    10: (5.2418, -8.9502e-03, -2.2068e-03, -7.0854e-03, 2.2934e-03, -1.8598e-04, 0.0, 0.0),
    11: (-8.3571, 7.3297e-02, -2.8902e-02, 3.6114e-03, 1.1395e-03, -4.7956e-04, 6.1037e-05, -2.6308e-06),
    12: (1.1967, 4.2408e-02, -5.9246e-02, 3.4638e-02, -9.3026e-03, 1.2885e-03, -9.0034e-05, 2.5327e-06),
    13: (-8.525, -4.1372e-02, 9.068e-03, -1.1766e-03, 5.333e-05, 3.5611e-06, -4.7937e-07, 1.4972e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9395519B2/embodiment-4")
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
