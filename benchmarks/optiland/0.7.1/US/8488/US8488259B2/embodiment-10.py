"""US8488259B2/embodiment-10: miniature camera lens, 5 elements, 4.2 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.252, None),  # 1: stop
    (1.47191, 0.683, (1.544, 55.9)),
    (-80.7305, 0.068, None),
    (17.9255, 0.261, (1.634, 23.8)),
    (2.54462, 0.226, None),  # 5
    (INF, 0.261, None),
    (-6.5536, 0.317, (1.634, 23.8)),
    (-8.1701, -0.094, None),
    (INF, 0.449, None),
    (-2.46774, 0.657, (1.544, 55.9)),  # 10
    (-0.8519, -0.425, None),
    (INF, 0.749, None),
    (-3.3729, 0.28, (1.544, 55.9)),
    (1.56157, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.586, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.94912, 2.24598e-01, -1.75034e-01, 1.29145e-01, -2.5679e-02, -5.33633e-02, 5.77347e-03),
    3: (90.0, -2.3171e-02, 5.00413e-02, -1.89335e-01, 2.46953e-01, -3.59568e-01, 1.99807e-01),
    4: (71.2118, -5.82451e-03, 3.07208e-02, 1.86457e-01, -6.83428e-01, 6.80366e-01, -2.00362e-01),
    5: (4.48426, -1.28013e-02, 5.07716e-02, 1.30319e-01, -3.71927e-01, 3.11506e-01, -3.32735e-03),
    7: (-47.8291, -2.00349e-01, -1.46295e-01, 2.58954e-01, -1.83764e-01, 5.77426e-02, 0.0),
    8: (50.0, -1.17246e-01, -9.11992e-02, 1.33925e-01, -4.10641e-02, 1.52543e-02, 0.0),
    10: (2.01179, -2.2727e-02, 9.23563e-02, -1.71428e-01, 1.97411e-01, -9.54207e-02, 1.73535e-02),
    11: (-3.04635, -1.02892e-01, 1.15435e-01, -8.6951e-02, 4.34388e-02, -9.82896e-03, 6.09132e-04),
    13: (-43.8728, -3.09564e-03, -2.13157e-02, 8.24732e-03, -5.89019e-04, -1.18677e-04, 1.53546e-05),
    14: (-12.8054, -5.28365e-02, 1.27531e-02, -4.09172e-03, 9.51346e-04, -1.30875e-04, 8.33593e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8488259B2/embodiment-10")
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
