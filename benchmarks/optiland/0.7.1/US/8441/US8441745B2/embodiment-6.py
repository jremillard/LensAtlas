"""US8441745B2/embodiment-6: wide-angle lens, 4 elements, 1.28 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.28 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.7249, 0.737, (1.544, 55.9)),  # 1
    (14.9498, 0.274, None),
    (INF, 0.066, None),  # 3: stop
    (-0.90238, 0.396, (1.544, 55.9)),
    (-0.95238, 0.035, None),  # 5
    (1.10503, 0.853, (1.544, 55.9)),
    (-0.4991, 0.126, None),
    (-0.29606, 0.25, (1.633, 23.4)),
    (-0.62653, 0.4, None),
    (INF, 0.4, (1.516, 64.1)),  # 10
    (INF, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 3.00257e-01, -2.43782e-01, 1.62434e-01, -4.49697e-02, 0.0, 0.0),
    2: (-90.0, 1.01094e+00, -2.53707e+00, 5.7995e+00, -8.05769e+00, 0.0, 0.0),
    4: (2.55908, 6.13323e-02, -4.10802e+00, 8.62283e+01, -7.58625e+02, 2.47314e+02, 3.19074e-06),
    5: (2.20613, -1.91489e+00, 1.42041e+01, -4.89796e+01, 6.67499e+01, 4.92442e-06, 3.14779e-06),
    6: (-33.0955, 3.62608e-01, -5.71917e-01, 8.15897e-01, -4.32034e-01, 0.0, 0.0),
    7: (-2.88973, -8.01187e-01, 1.56821e+00, -8.25253e-01, 4.17135e-01, 0.0, 0.0),
    8: (-2.00387, 5.5614e-01, -8.7239e-01, 1.07419e+00, -6.48163e-01, 0.0, 0.0),
    9: (-3.56455, 1.08734e+00, -1.30167e+00, 7.6898e-01, -2.16572e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441745B2/embodiment-6")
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
