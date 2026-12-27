"""US8582219B2/table-10: miniature camera lens, 3 elements, 3.92 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.92 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.194, None),  # 1: stop
    (-116.144, 1.124, (1.544, 55.9)),
    (-1.60647, 0.859, None),
    (-0.64933, 0.501, (1.632, 23.4)),
    (-1.20478, 0.054, None),  # 5
    (1.76645, 1.446, (1.514, 56.8)),
    (4.7906, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.883, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -7.77668e-02, -2.97839e-02, -3.74519e-02, 4.12467e-02, -4.59866e-02, 1.1672e-02, 0.0),
    3: (-0.451379, -4.75341e-02, 1.05719e-02, -1.2592e-02, 5.17823e-03, 1.11498e-03, -3.63634e-03, 1.10122e-03),
    4: (-1.9185, 7.14087e-02, 3.55338e-02, -2.01673e-02, 4.99003e-03, -5.95534e-04, 2.60398e-05, -2.83506e-07),
    5: (-3.74258, 1.2212e-02, 3.76926e-02, -1.00069e-02, -2.6716e-03, 2.0317e-03, -2.87422e-04, 3.27554e-07),
    6: (-3.8563, -3.08542e-03, 3.73071e-03, -1.17415e-03, 8.53846e-05, -9.02579e-05, 3.76247e-05, -4.35877e-06),
    7: (1.1739, 8.63311e-03, 1.33702e-03, -1.62321e-03, -8.88797e-05, 1.65016e-04, -3.54292e-05, 2.51752e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8582219B2/table-10")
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
