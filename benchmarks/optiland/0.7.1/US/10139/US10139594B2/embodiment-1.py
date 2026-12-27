"""US10139594B2/embodiment-1: camera lens, 4 elements, 11.55 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.55 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.299, None),  # 1: stop
    (4.607, 2.139, (1.545, 56)),
    (-6.264, 0.218, None),
    (-10.123, 2.59, (1.639, 23.5)),
    (9.659, 0.499, None),  # 5
    (10.346, 1.013, (1.639, 23.3)),
    (32.494, 0.527, None),
    (-1.866, 0.43, (1.544, 55.9)),
    (-2.918, 0.771, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 3.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28922, -4.7858e-03, 6.2797e-04, -1.8834e-03, 1.2877e-03, -4.9953e-04, 9.6468e-05, -7.2123e-06),
    3: (3.7255, -2.7359e-03, -1.6123e-03, 1.1079e-03, -2.814e-04, 4.0205e-05, -2.6956e-06, 0.0),
    4: (15.031, 7.0808e-03, -9.6466e-04, 1.1546e-03, -1.5895e-04, -2.8192e-06, 1.3662e-06, 0.0),
    5: (-65.107, -3.1548e-03, 1.1715e-03, 6.3816e-04, -1.0513e-04, 9.3966e-06, 0.0, 0.0),
    6: (-90.0, -4.1911e-02, 3.1214e-03, -4.8993e-03, 2.6066e-03, -7.5813e-04, 9.9395e-05, 0.0),
    7: (87.701, -4.8599e-02, 1.8951e-02, -6.0491e-03, 1.1626e-03, -1.1122e-04, 1.5963e-06, 0.0),
    8: (-0.27975, 7.5987e-04, 6.2405e-02, -3.2223e-02, 8.6768e-03, -1.1925e-03, 6.0621e-05, 4.0831e-07),
    9: (0.051928, 1.071e-02, 3.3931e-02, -2.0084e-02, 6.1153e-03, -1.1107e-03, 1.1212e-04, -4.7566e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-1")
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
