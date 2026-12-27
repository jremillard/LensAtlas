"""US8441745B2/embodiment-2: miniature camera lens, 4 elements, 1.29 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.29 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.3993, 1.047, (1.544, 55.9)),  # 1
    (-6.4928, 0.475, None),
    (INF, 0.074, None),  # 3: stop
    (-0.81327, 0.386, (1.544, 55.9)),
    (-0.84827, 0.025, None),  # 5
    (1.19942, 0.902, (1.544, 55.9)),
    (-0.4946, 0.111, None),
    (-0.29934, 0.272, (1.634, 23.8)),
    (-0.68456, 0.4, None),
    (INF, 0.4, (1.516, 64.1)),  # 10
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.48524e-01, -7.19081e-02, 2.36915e-02, -3.56692e-03, 0.0, 0.0),
    2: (-21.2154, 4.04e-01, -6.06725e-01, 4.98249e-01, -2.15125e-01, 0.0, 0.0),
    4: (1.62956, 2.75495e-01, -6.93434e+00, 1.13701e+02, -6.49132e+02, -4.69659e-08, -3.45169e-08),
    5: (1.23795, -7.692e-01, 4.00938e+00, -5.50363e-01, -1.07179e+01, -5.76446e-08, -3.5573e-08),
    6: (-24.9291, 3.42038e-01, -4.62094e-01, 6.33057e-01, -2.87204e-01, 0.0, 0.0),
    7: (-3.24218, -8.78871e-01, 1.61465e+00, -1.59886e+00, 1.6737e+00, 0.0, 0.0),
    8: (-2.17596, 3.94783e-01, -1.03749e+00, 1.60349e+00, -4.79334e-01, 0.0, 0.0),
    9: (-4.28093, 1.04708e+00, -1.37697e+00, 9.88754e-01, -2.98073e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441745B2/embodiment-2")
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
