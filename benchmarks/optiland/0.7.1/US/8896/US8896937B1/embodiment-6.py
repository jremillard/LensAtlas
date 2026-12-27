"""US8896937B1/embodiment-6: miniature camera lens, 4 elements, 1.34 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.34 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.008, None),  # 1: stop
    (1.465, 0.315, (1.544, 55.9)),
    (-1.079, 0.177, None),
    (-0.559, 0.13, (1.634, 23.8)),
    (-1.137, 0.033, None),  # 5
    (-0.972, 0.38, (1.544, 55.9)),
    (-0.437, 0.032, None),
    (0.623, 0.227, (1.535, 55.7)),
    (0.333, 0.42, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.134, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (7.9108, -1.2651e+00, -3.6542e+00, -4.4135e+01, -7.9372e+01, 0.0, 0.0, 0.0),
    3: (-4.667, -2.5911e+00, 1.563e+00, -3.2291e+01, 4.5918e+01, 0.0, 0.0, 0.0),
    4: (-11.616, -9.5775e+00, 6.8649e+01, -1.8659e+02, -8.5143e+02, 8.3322e+03, -1.7507e+04, 0.0),
    5: (-12.229, 1.9451e+00, -3.8588e+01, 3.2246e+02, -1.3688e+03, 2.9114e+03, -2.4459e+03, 0.0),
    6: (0.50888, 7.197e+00, -6.5905e+01, 3.3867e+02, -9.0411e+02, 1.225e+03, -5.973e+02, -1.8033e+02),
    7: (-5.3272, -2.5843e+00, 1.6305e+01, -4.2343e+01, -1.3428e+02, 1.1282e+03, -2.0464e+03, 9.2343e+02),
    8: (-4.6648, -1.1771e+00, 1.3164e-01, -6.4204e-01, 7.345e+00, -1.2987e+01, 9.9727e+00, -3.0573e+00),
    9: (-3.6411, -8.2441e-01, 2.7481e-01, 2.1776e+00, -6.3554e+00, 8.1342e+00, -5.166e+00, 1.3024e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8896937B1/embodiment-6")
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
