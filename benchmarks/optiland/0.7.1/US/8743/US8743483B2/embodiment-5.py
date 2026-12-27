"""US8743483B2/embodiment-5: miniature camera lens, 6 elements, 3.21 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.21 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.018, 0.24, (1.65, 21.4)),  # 1
    (1.59, 0.236, None),
    (INF, -0.182, None),  # 3: stop
    (1.606, 0.466, (1.592, 68.4)),
    (-28.043, 0.621, None),  # 5
    (-2.519, 0.309, (1.65, 21.4)),
    (-5.508, 0.15, None),
    (2.569, 0.432, (1.544, 55.9)),
    (3.448, 0.175, None),
    (24.905, 0.362, (1.544, 55.9)),  # 10
    (-1.851, 0.198, None),
    (4.919, 0.502, (1.544, 55.9)),
    (0.972, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.15, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.1714, -6.0455e-02, -3.0128e-02, 2.5953e-02, -8.6217e-02, 1.0964e-01, -4.2892e-02, 0.0),
    2: (-0.6706, -1.5974e-01, -2.6528e-02, 9.8189e-02, -2.2381e-01, 2.956e-01, -1.4118e-01, 0.0),
    4: (-1.508, -1.6535e-02, 2.0884e-02, -1.1368e-02, 6.2743e-02, -7.026e-02, 0.0, 0.0),
    5: (-20.0, -2.5877e-02, 1.7314e-02, -5.9402e-02, 1.1582e-01, -1.1168e-01, 0.0, 0.0),
    6: (3.4387, -6.4063e-02, -1.111e-02, -1.4835e-01, 6.4215e-01, -5.6528e-01, 1.2352e-01, 0.0),
    7: (-3.655, -9.3251e-02, -1.4043e-01, 2.5564e-01, -7.3252e-02, 1.0176e-02, -6.1412e-03, 0.0),
    8: (-2.0083, -4.508e-02, -1.5645e-01, 1.2483e-01, -2.0172e-02, -1.733e-02, 5.3084e-03, 0.0),
    9: (-20.0, 1.514e-01, -3.481e-01, 1.8567e-01, 4.0567e-03, -4.0837e-02, 1.4307e-02, -1.5352e-03),
    10: (-20.0, 3.2559e-01, -3.3689e-01, 1.3214e-01, -1.4549e-02, -7.4634e-03, 2.8278e-03, -2.8423e-04),
    11: (-2.2457, 4.3311e-01, -2.7418e-01, 7.9443e-02, -8.1449e-03, -1.0852e-03, 3.0788e-04, -1.7968e-05),
    12: (-0.66419, -1.8491e-01, 5.5484e-02, 1.8697e-02, -1.4721e-02, 3.4374e-03, -3.5194e-04, 1.3199e-05),
    13: (-4.6486, -1.3827e-01, 9.1226e-02, -4.0468e-02, 1.1007e-02, -1.8383e-03, 1.7432e-04, -7.1113e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743483B2/embodiment-5")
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
