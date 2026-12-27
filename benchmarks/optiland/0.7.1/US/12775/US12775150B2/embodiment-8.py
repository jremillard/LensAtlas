"""US12775150B2/embodiment-8: wide-angle lens, 6 elements, 1.73 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.73 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.4014, 0.583, (1.713, 53.8)),  # 1
    (2.0871, 1.729, None),
    (-2.5166, 0.739, (1.544, 56)),
    (-1.1977, 0.038, None),
    (1.5865, 0.412, (1.697, 16.3)),  # 5
    (1.0492, 0.226, None),
    (INF, -0.079, None),  # 7: stop
    (1.8694, 0.776, (1.544, 56)),
    (-2.4987, 0.05, None),
    (6.6329, 0.281, (1.697, 16.3)),  # 10
    (3.4582, 0.505, None),
    (INF, 0.112, None),
    (4.7032, 0.617, (1.535, 55.9)),
    (2.5845, 0.404, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.308, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (6.39341, -1.00079e-04, 1.83527e-04, 7.15706e-05, -1.82493e-05, 1.46092e-06, -3.99794e-08, 0.0, 0.0, 0.0),
    2: (0.0976123, 5.80337e-03, -1.36502e-02, 2.00132e-02, -1.36292e-02, 4.92694e-03, -6.94463e-04, 0.0, 0.0, 0.0),
    3: (-1.94296, -6.89946e-02, 8.11751e-02, -4.62229e-02, 9.79878e-03, 9.73741e-04, -4.30657e-04, 0.0, 0.0, 0.0),
    4: (-6.59322, -5.27627e-02, 8.33091e-02, -9.84561e-02, 7.5272e-02, -3.30428e-02, 6.51446e-03, 0.0, 0.0, 0.0),
    5: (-4.46863, 1.00149e-01, 1.82949e-01, -7.36092e-01, 1.08983e+00, -1.06859e+00, 4.16642e-01, 0.0, 0.0, 0.0),
    6: (-0.394996, -6.91748e-01, 1.94157e+00, -4.11076e+00, 1.99475e+00, 1.61921e+01, -5.25231e+01, 6.73371e+01, -3.1268e+01, 0.0),
    8: (0.571506, -1.10308e-01, 2.97996e-01, 2.81075e-01, -2.34354e+00, 4.19801e+00, -2.59989e+00, 0.0, 0.0, 0.0),
    9: (2.15606, -9.81382e-01, 4.87416e+00, -1.43435e+01, 2.45039e+01, -2.27674e+01, 9.18252e+00, 0.0, 0.0, 0.0),
    10: (-86.3023, -1.17761e+00, 4.93513e+00, -1.54186e+01, 2.97101e+01, -3.5131e+01, 2.15925e+01, -4.5627e+00, 0.0, 0.0),
    11: (-67.526, -1.73356e-01, 5.52117e-01, -7.84558e-01, 2.66144e-01, 6.67651e-01, -8.13729e-01, 2.8192e-01, 0.0, 0.0),
    13: (2.43743, -2.69602e-01, 2.93613e-01, -3.51951e-01, 3.68427e-01, -2.64779e-01, 1.22262e-01, -3.45698e-02, 5.41882e-03, -3.58125e-04),
    14: (0.187947, -2.22884e-01, 1.57687e-01, -1.31544e-01, 8.77753e-02, -4.28206e-02, 1.45862e-02, -3.27074e-03, 4.2852e-04, -2.44881e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-8")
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
