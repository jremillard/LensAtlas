"""US10429617B2/embodiment-3: miniature camera lens, 7 elements, 1.683 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.683 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.92775348, 5.416, (1.544, 55.96)),  # 1
    (3.42459803, 27.666, None),
    (-26.19092279, 15.434, (1.643, 22.47)),
    (-13.47344611, 4.662, None),
    (INF, 0.2, None),  # 5: stop
    (9.8945363, 2.997, (1.535, 56.27)),
    (-6.259091598, 0.611, None),
    (-8.47870195, 0.684, (1.643, 22.47)),
    (8.114529866, 0.257, None),
    (12.99542944, 2.738, (1.544, 55.96)),  # 10
    (-5.496560088, 0.201, None),
    (-751.0405089, 2.411, (1.544, 55.96)),
    (-5.333336498, 0.076, None),
    (-6.930388612, 0.629, (1.643, 22.47)),
    (30.59020079, 1.733, None),  # 15
    (INF, 1.4, (1.517, 64.2)),
    (INF, 0.631, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.83672, 4.167888e-06, -8.449719e-09, 5.020418e-12, -9.898266e-16, 0.0, 0.0),
    2: (-0.8853498, -6.780155e-04, 1.897896e-05, -2.541926e-07, 1.240046e-09, -1.022898e-15, -4.220308e-25),
    3: (0.0, -3.430706e-05, 7.056856e-08, 8.159797e-10, 8.570506e-12, -5.166425e-14, -5.484024e-23),
    4: (-1.255837, 1.843762e-04, -1.785959e-06, 1.948013e-08, -4.445057e-11, 1.040584e-13, -4.51977e-25),
    6: (0.0, -2.066576e-04, -1.540397e-04, 1.40846e-05, -2.741701e-06, -1.922407e-18, -3.749878e-25),
    7: (0.0, 2.02525e-04, -4.016647e-04, 2.41262e-05, -1.115654e-06, -4.541726e-18, -3.748189e-25),
    8: (0.0, -3.352201e-03, -2.160954e-04, 2.42458e-05, 1.382826e-08, 4.492257e-19, -3.750357e-25),
    9: (0.0, -3.091858e-03, 1.377575e-04, -3.460604e-06, 1.078735e-08, 2.519247e-18, -3.747062e-25),
    10: (0.0, -2.744151e-04, 4.956075e-06, 2.092992e-06, -1.435937e-08, -1.526479e-18, -3.750219e-25),
    11: (0.0, 1.358191e-03, -4.592042e-06, 2.970272e-06, 1.702836e-07, -2.749622e-17, -3.750857e-25),
    12: (0.0, -1.825414e-04, -1.266936e-04, 5.146366e-06, -6.207953e-08, 2.52213e-17, -3.74892e-25),
    13: (0.0, 1.516125e-03, 4.207806e-06, 8.095212e-08, 7.793424e-08, -2.851015e-17, -3.754732e-25),
    14: (0.0, 1.502863e-03, 4.91233e-05, -5.968536e-07, -1.085917e-08, 1.080894e-17, -3.730828e-25),
    15: (0.0, -1.617167e-04, 1.812244e-06, -6.870529e-08, -8.048746e-09, 8.534476e-18, -3.792686e-25),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429617B2/embodiment-3")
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
