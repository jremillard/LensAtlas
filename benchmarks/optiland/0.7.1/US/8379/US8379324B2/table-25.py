"""US8379324B2/table-25: miniature camera lens, 5 elements, 4.36 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.36 / 2.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.245, None),  # 1: stop
    (1.53714, 0.541, (1.544, 55.9)),
    (-93.3216, 0.083, None),
    (8.4756, 0.258, (1.65, 21.4)),
    (2.39231, 0.483, None),  # 5
    (-4.6017, 0.732, (1.544, 55.9)),
    (-3.2061, 0.43, None),
    (-16.6034, 0.788, (1.544, 55.9)),
    (-1.17323, 0.249, None),
    (-1.00821, 0.335, (1.544, 55.9)),  # 10
    (9.3458, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.286, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.470073, 2.75624e-02, 1.97564e-02, -8.31019e-03, 3.60011e-02, -3.08206e-02, 1.47229e-02, 0.0),
    3: (100.0, 3.74869e-02, -1.64857e-02, 3.42619e-02, -4.74857e-02, 1.79904e-02, -1.63474e-02, 0.0),
    4: (-5.0, -2.60359e-03, 8.22007e-03, -2.11831e-02, 6.05183e-02, -1.13257e-01, 1.5618e-02, 0.0),
    5: (-1.94574, 1.47472e-02, 4.64604e-02, 2.04546e-02, 3.73003e-03, 1.75175e-02, 1.20738e-03, 0.0),
    6: (0.461178, -1.05959e-01, 4.0934e-02, -1.30248e-01, 8.65006e-02, 1.24392e-02, 3.12046e-02, 0.0),
    7: (-1.69932, -1.55872e-01, 5.25804e-02, -7.12227e-02, 6.02928e-02, -3.65624e-02, 1.3123e-02, 0.0),
    8: (73.0718, -1.94245e-01, 2.90886e-02, 3.61147e-03, -8.71349e-03, 1.1758e-02, -5.19556e-03, 0.0),
    9: (-0.787674, 6.59688e-02, -1.80552e-02, 3.26318e-02, -1.23e-02, 1.06168e-03, 1.01428e-04, 0.0),
    10: (-1.65264, 1.19636e-01, -4.26393e-02, 7.60087e-03, -6.31923e-04, 5.83293e-05, -4.21234e-06, -1.10947e-07),
    11: (-1.0, -1.09722e-02, -1.04576e-02, 2.23618e-03, -6.93179e-05, -3.40002e-05, -1.97031e-06, 9.46402e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8379324B2/table-25")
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
