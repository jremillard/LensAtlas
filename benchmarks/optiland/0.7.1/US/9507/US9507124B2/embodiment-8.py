"""US9507124B2/embodiment-8: wide-angle lens, 4 elements, 1.39 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.39 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.762, 0.3, (1.634, 23.8)),  # 1
    (0.717, 0.845, None),
    (INF, 0.081, None),  # 3: stop
    (4.709, 0.733, (1.544, 55.9)),
    (-0.932, 0.07, None),  # 5
    (7.412, 0.656, (1.544, 55.9)),
    (-0.5, 0.04, None),
    (-0.563, 0.25, (1.634, 23.8)),
    (100.0, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.696, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.28491, 8.9482e-01, -1.7298e+00, 3.4292e+00, -3.8627e+00, 1.488e+00, 0.0, 0.0),
    2: (-2.6796, 2.7286e+00, -2.0392e+00, 4.4126e+00, 2.9041e+01, -6.6571e+01, 0.0, 0.0),
    4: (-73.234, 9.0878e-02, -1.8727e+00, 2.4158e+01, -1.8691e+02, 6.2334e+02, -7.0874e+02, 0.0),
    5: (-0.34659, 3.8477e-01, -1.2862e+00, 1.9962e+00, -3.4605e+00, 3.9044e+00, -1.7012e+00, 0.0),
    6: (-3.3332, 2.1416e-01, -3.5268e-01, -1.1955e+00, 2.1516e+00, -9.1187e-01, 2.5721e-01, 0.0),
    7: (-3.0131, 3.1968e-01, -2.3389e+00, 5.2797e+00, -5.6892e+00, 2.9616e+00, -1.1138e-01, 0.0),
    8: (-2.8568, 1.5916e+00, -9.4809e+00, 2.3718e+01, -2.7486e+01, 1.1376e+01, 4.5134e+00, -4.0926e+00),
    9: (-2.5236, 9.4693e-01, -4.2405e+00, 1.0021e+01, -1.3775e+01, 1.1082e+01, -4.8026e+00, 8.5274e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507124B2/embodiment-8")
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
