"""US8345358B2/embodiment-3: miniature camera lens, 5 elements, 4.97 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.97 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.9031, 0.5, (1.544, 55.9)),  # 1
    (1.52719, 2.625, None),
    (5.8436, 0.731, (1.544, 55.9)),
    (39.5257, 0.087, None),
    (INF, 0.265, None),  # 5: stop
    (5.106, 1.985, (1.62, 60.3)),
    (-5.106, 0.558, None),
    (6.1171, 0.379, (1.65, 21.4)),
    (2.26093, 0.273, None),
    (15.5182, 0.761, (1.544, 55.9)),  # 10
    (-6.84, 3.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 2.275, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-9.67365, 2.98561e-03, 1.04816e-04, -3.37644e-05, 1.10343e-06, 0.0, 0.0),
    2: (-1.68564, 2.3859e-02, 3.86679e-03, -3.41349e-04, 1.58511e-04, 0.0, 0.0),
    3: (0.167011, -4.08657e-03, 2.454e-03, -7.78605e-04, 1.68737e-04, 0.0, 0.0),
    4: (99.0, -7.00761e-03, 2.14683e-03, -7.24526e-04, 1.84945e-04, 0.0, 0.0),
    8: (-94.1194, -4.55826e-02, 7.60709e-03, -8.04223e-04, 2.92612e-05, 1.0302e-05, -4.43366e-07),
    9: (-9.75135, -2.01345e-02, 2.30888e-03, 9.26813e-04, -9.83143e-05, 0.0, 0.0),
    10: (-1.0, -1.5832e-02, 5.8029e-03, 5.16494e-04, -1.39156e-04, 0.0, 0.0),
    11: (-50.429, -1.32994e-02, 7.71855e-03, -5.14221e-04, -1.72975e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8345358B2/embodiment-3")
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
