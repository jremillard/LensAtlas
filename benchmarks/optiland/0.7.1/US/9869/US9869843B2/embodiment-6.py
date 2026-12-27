"""US9869843B2/embodiment-6: miniature camera lens, 4 elements, 2.907 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.907 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.476081, 0.676, (1.544, 56.09)),
    (9.13957, 0.211, None),
    (5.686718, 0.218, (1.642, 22.46)),
    (2.569368, 0.329, None),  # 5
    (-2.47272, 0.676, (1.544, 56.09)),
    (-0.922975, 0.027, None),
    (1.790752, 0.498, (1.544, 56.09)),
    (0.765584, 0.316, None),
    (INF, 0.22, (1.517, 64.13)),  # 10
    (INF, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.294344, 1.285533e-01, 2.220165e-02, -3.977141e-01, 6.628288e-01, -5.166019e-01, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.748593e-01, -1.900763e-01, 2.167525e-01, -1.574956e-01, 2.47494e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -3.502257e-01, -6.712673e-01, 1.442109e+00, -9.768362e-02, -1.21371e+00, 7.411765e-01, 0.0, 0.0, 0.0),
    5: (4.201548, -1.663531e-01, -4.507822e-01, 9.131616e-01, 2.02371e-01, -1.26638e+00, 7.475206e-01, 0.0, 0.0, 0.0),
    6: (0.0, 2.600929e-01, -6.138616e-01, 1.049916e+00, -1.684801e+00, 1.840371e+00, -8.459899e-01, 0.0, 0.0, 0.0),
    7: (-1.653491, 3.106971e-02, 1.15789e-01, -5.261652e-01, 1.082951e+00, -1.555155e+00, 1.580186e+00, -9.172569e-01, 2.442477e-01, -1.872982e-02),
    8: (0.0, -5.852337e-01, 7.580762e-01, -8.940737e-01, 7.461471e-01, -3.918453e-01, 1.219895e-01, -2.050533e-02, 1.41758e-03, 0.0),
    9: (-3.972093136, -3.205328e-01, 4.478389e-01, -4.81986e-01, 3.523756e-01, -1.728184e-01, 5.601946e-02, -1.152475e-02, 1.364196e-03, -7.087098e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9869843B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
