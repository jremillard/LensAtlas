"""US8810921B1/embodiment-1: miniature camera lens, 5 elements, 2.91 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.91 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.548, 0.369, (1.544, 55.9)),
    (2.246, 0.122, None),
    (2.025, 0.326, (1.544, 55.9)),
    (7.549, 0.395, None),  # 5
    (-2.632, 0.299, (1.64, 23.3)),
    (-10.586, 0.101, None),
    (-2.299, 0.63, (1.544, 55.9)),
    (-0.765, 0.04, None),
    (1.628, 0.447, (1.544, 55.9)),  # 10
    (0.658, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.506, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.3697, 1.9712e-01, 7.6942e-03, -3.0998e+00, 1.5929e+01, -4.2524e+01, 5.7294e+01, -3.1203e+01),
    3: (-1.0, -1.9623e-01, -7.3631e-01, 3.0241e+00, -9.9327e+00, 1.6669e+01, -1.1527e+01, 1.5444e+00),
    4: (-0.50516, -1.8535e-01, -6.3695e-01, 2.3473e+00, -8.9043e+00, 1.7761e+01, -1.3797e+01, 2.8006e+00),
    5: (6.2499, -1.0711e-01, -3.8814e-01, 1.1084e+00, -4.3737e+00, 1.0797e+01, -1.1725e+01, 4.6723e+00),
    6: (-16.416, -3.9834e-01, -6.0927e-01, 2.3937e+00, -8.7437e+00, 2.3195e+01, -2.8714e+01, 1.2992e+01),
    7: (62.306, -1.2739e-01, 6.1926e-01, -4.0189e+00, 9.0409e+00, -9.2392e+00, 4.4608e+00, -8.1525e-01),
    8: (0.6541, 1.399e-01, 1.1181e+00, -6.3056e+00, 1.324e+01, -1.3684e+01, 7.0892e+00, -1.4871e+00),
    9: (-3.5244, -3.1322e-01, 4.4442e-01, -4.7095e-01, 1.5607e-01, 3.6547e-01, -3.4147e-01, 8.0665e-02),
    10: (-0.27934, -4.8125e-01, 3.3483e-01, -1.6646e-01, 6.3835e-02, -1.9696e-02, 4.1469e-03, -4.209e-04),
    11: (-4.0335, -2.133e-01, 1.7834e-01, -1.102e-01, 4.6072e-02, -1.2181e-02, 1.8141e-03, -1.157e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8810921B1/embodiment-1")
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
