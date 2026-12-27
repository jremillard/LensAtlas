"""US8908288B2/embodiment-3: miniature camera lens, 5 elements, 1.57 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.57 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.69, 0.278, (1.634, 23.8)),  # 1
    (1.669, 0.177, None),
    (INF, -0.031, None),  # 3: stop
    (2.044, 0.363, (1.544, 55.9)),
    (-2.514, 0.096, None),  # 5
    (-3.068, 0.25, (1.634, 23.8)),
    (2.833, 0.071, None),
    (-2.496, 0.543, (1.544, 55.9)),
    (-0.518, 0.03, None),
    (0.786, 0.3, (1.544, 55.9)),  # 10
    (0.418, 0.325, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.05, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.059, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.80191, 3.5517e-01, 5.2649e-01, -3.2531e+00, 1.1833e+01, -1.6576e+01, 0.0, 0.0),
    2: (0.057452, 1.2097e+00, -2.5983e+00, 2.8413e+01, -8.7768e+01, 8.5619e+01, 0.0, 0.0),
    4: (3.5432, 3.2434e-01, -7.623e-01, 3.8097e+00, -5.7095e+01, 0.0, 0.0, 0.0),
    5: (0.99035, -1.5771e+00, 1.3395e+00, -1.5543e+01, 4.2709e+01, 0.0, 0.0, 0.0),
    6: (1.0, -3.0559e+00, 4.4098e+00, -3.9788e+01, 2.0774e+02, -2.1499e+02, 0.0, 0.0),
    7: (-41.466, -9.3263e-01, 1.7935e+00, -3.3704e+00, 0.0, 0.0, 0.0, 0.0),
    8: (13.397, 9.1279e-01, -3.4215e+00, 1.4653e+01, -5.1011e+01, 1.1494e+02, -1.4209e+02, 7.2792e+01),
    9: (-1.6785, -3.0707e-01, -2.477e-01, 2.2432e+00, -4.4988e+00, 4.8248e+00, 1.6426e+01, -2.4445e+01),
    10: (-3.0485, -1.3608e+00, 2.511e+00, -3.7288e+00, 3.6723e+00, -2.2276e+00, 8.5905e-01, -1.7474e-01),
    11: (-3.1069, -8.7532e-01, 1.5484e+00, -2.1195e+00, 1.87e+00, -1.0131e+00, 3.0609e-01, -3.963e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908288B2/embodiment-3")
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
