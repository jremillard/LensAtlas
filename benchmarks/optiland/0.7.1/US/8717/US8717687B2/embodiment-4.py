"""US8717687B2/embodiment-4: miniature camera lens, 5 elements, 2.93 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.93 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (1.805, 0.887, (1.544, 55.9)),
    (-5.7867, 0.099, None),
    (-14.6627, 0.21, (1.64, 23.3)),
    (2.45305, 0.119, None),  # 5
    (INF, 0.07, None),
    (2.9307, 0.29, (1.634, 23.8)),
    (5.1693, 0.273, None),
    (-4.7124, 0.559, (1.544, 55.9)),
    (-0.88657, -0.2, None),  # 10
    (INF, 0.441, None),
    (-7.3735, 0.586, (1.544, 55.9)),
    (1.1784, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.179, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.760331, -4.97905e-02, 1.52398e-01, -4.70927e-01, 5.48027e-01, -2.00051e-01, -1.04085e-01, 9.24008e-04),
    3: (-1.0, -6.34052e-02, -1.26478e-01, 1.53661e-01, -4.65583e-01, 7.33617e-01, -8.55951e-01, 4.66939e-01),
    4: (-1.0, -2.3653e-01, 1.22811e-01, -4.52776e-01, 9.15628e-01, -1.45927e+00, 9.04509e-01, 4.52739e-03),
    5: (-6.22006, -1.59066e-01, 2.37077e-01, -3.19012e-01, 1.96007e-01, -6.62504e-02, -5.88262e-02, 5.31959e-02),
    7: (-59.6281, 1.25657e-01, -2.55785e-01, 2.10353e-01, -1.50363e-02, -6.23602e-02, -2.30061e-03, 1.34713e-02),
    8: (-1.0, -1.44714e-01, 4.31428e-01, -7.60826e-01, 5.4266e-01, -1.0761e-03, -1.98166e-01, 8.22001e-02),
    9: (-50.0, -2.19967e-01, 5.58424e-01, -5.35349e-01, 2.04949e-01, -2.90737e-02, -9.9606e-03, 4.56337e-03),
    10: (-3.56199, -1.86478e-01, 2.27068e-01, -2.25558e-02, -3.84136e-02, 5.35516e-03, -8.41452e-05, 0.0),
    12: (-1.0, 4.38957e-02, -9.22648e-02, 5.21013e-02, -1.29426e-02, 2.98839e-03, -1.08584e-03, 9.76452e-04),
    13: (-5.84526, -5.80981e-02, 2.24591e-02, -9.57564e-03, 2.35092e-03, -3.26519e-04, 1.63193e-05, 1.72167e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-4")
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
