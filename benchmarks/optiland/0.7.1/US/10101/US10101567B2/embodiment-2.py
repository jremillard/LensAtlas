"""US10101567B2/embodiment-2: miniature camera lens, 5 elements, 2.933 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.933 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (66.40521022, 1.807, (1.565, 58)),  # 1
    (11.42800482, 6.698, None),
    (-1846.059424, 6.401, (1.565, 58)),
    (7.80742188, 14.555, None),
    (INF, -0.093, None),  # 5: stop
    (12.26376952, 8.455, (1.565, 58)),
    (-9.36381786, 0.05, None),
    (8.853624299, 3.707, (1.565, 58)),
    (-5.446030318, 0.05, None),
    (-5.376228349, 3.206, (1.661, 20.4)),  # 10
    (17.28060778, 0.6, None),
    (INF, 0.5, (1.517, 64.135)),
    (INF, 3.64, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.2760818, -3.985045e-07, -1.454211e-09, 8.054987e-13, 2.812251e-14),
    2: (-0.2953288, -1.236862e-04, -6.541136e-09, -3.884602e-10, -1.156286e-16),
    3: (-50.0, -5.515974e-06, -5.917431e-08, -4.328105e-10, -8.733975e-13),
    4: (0.001166687, 4.447619e-04, 3.680621e-06, -9.310675e-08, -1.069383e-14),
    6: (-0.2405905, -3.432528e-04, -5.956909e-06, -2.839445e-07, 2.503566e-10),
    7: (0.4692044, -1.748196e-04, 9.404724e-07, 3.072535e-07, -1.012027e-08),
    8: (-1.03679, -1.519665e-04, -3.077811e-06, -2.95309e-07, -2.703738e-08),
    9: (-0.810052, 4.595245e-04, 3.522857e-05, 5.059092e-08, -2.633892e-08),
    10: (-0.8772954, 6.300031e-04, 2.757624e-05, 1.091063e-06, -2.292062e-08),
    11: (12.03953, 7.811457e-04, -4.594072e-05, 6.852191e-07, 1.151372e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10101567B2/embodiment-2")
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
