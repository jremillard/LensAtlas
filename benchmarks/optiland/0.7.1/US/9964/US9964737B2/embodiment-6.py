"""US9964737B2/embodiment-6: miniature camera lens, 6 elements, 4.725 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.725 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.049, None),  # 1: stop
    (6.418087091, 0.672, (1.544, 55.96)),
    (-26.30906178, 0.0, None),
    (INF, 0.275, None),
    (5.848782949, 0.35, (1.642, 22.46)),  # 5
    (2.876462474, 0.24, None),
    (3.356045179, 0.896, (1.544, 55.96)),
    (44.347765, 0.703, None),
    (-1.989874935, 0.9, (1.544, 55.96)),
    (-1.189492013, 0.05, None),  # 10
    (3.076572727, 0.374, (1.642, 22.46)),
    (5.186796264, 0.119, None),
    (11.61085018, 0.525, (1.642, 22.46)),
    (1.621265352, 0.658, None),
    (INF, 0.42, (1.517, 64.13)),  # 15
    (INF, 1.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.577098, -1.614981e-02, 8.056891e-02, -4.653965e-01, 1.204634e+00, -1.73963e+00, 1.424545e+00, -6.196196e-01, 1.112092e-01),
    3: (-89.99993, -3.997416e-02, 1.457079e-02, -4.679363e-02, 4.733791e-02, -2.586364e-02, 6.877498e-03, -6.474023e-04, 0.0),
    5: (4.563346, -7.208836e-02, 4.244343e-02, -6.121506e-02, 4.888158e-02, -2.446287e-02, 6.885859e-03, -7.941251e-04, 0.0),
    6: (-18.09963, -9.100254e-03, 7.365986e-03, -2.16861e-02, 1.763777e-02, -8.521531e-03, 2.260578e-03, -2.434879e-04, 0.0),
    7: (-24.90308, 1.380851e-02, -1.679258e-02, 3.730947e-03, 2.299739e-03, -2.760546e-03, 9.205001e-04, -9.939355e-05, 0.0),
    8: (-68.50519, -1.981236e-02, 5.712571e-03, -4.26048e-03, 1.643507e-03, -4.893522e-04, 4.688325e-05, 3.121277e-06, 0.0),
    9: (-0.7466137, 4.183082e-03, 7.835227e-03, -1.190465e-02, 1.075991e-02, -4.502008e-03, 8.640735e-04, -6.118012e-05, 0.0),
    10: (-2.475324, -5.101796e-02, 2.15714e-02, -1.218916e-02, 5.851308e-03, -1.589657e-03, 2.234021e-04, -1.220043e-05, 0.0),
    11: (0.06783026, -1.493594e-02, -3.432182e-02, 1.983464e-02, -5.176528e-03, 6.714175e-04, -4.404655e-05, 1.280996e-06, 0.0),
    12: (-3.036461, 1.701641e-01, -1.905458e-01, 8.377814e-02, -1.938203e-02, 2.494756e-03, -1.700367e-04, 4.805152e-06, 0.0),
    13: (-89.99813, 1.988599e-01, -1.749846e-01, 6.648101e-02, -1.354048e-02, 1.548485e-03, -9.409444e-05, 2.368132e-06, 0.0),
    14: (-4.697678, -2.308567e-04, -8.463408e-03, 2.891136e-03, -4.909239e-04, 4.670323e-05, -2.374731e-06, 4.99921e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9964737B2/embodiment-6")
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
