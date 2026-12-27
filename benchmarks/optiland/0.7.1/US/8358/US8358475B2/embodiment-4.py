"""US8358475B2/embodiment-4: miniature camera lens, 4 elements, 4.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.03 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.31897, 0.383, (1.544, 55.9)),  # 1
    (2.98174, 0.057, None),
    (INF, 0.023, None),  # 3: stop
    (2.32757, 0.276, (1.544, 55.9)),
    (6.8748, 0.971, None),  # 5
    (-1.29791, 0.403, (1.544, 55.9)),
    (-1.36433, 0.393, None),
    (1.48451, 0.559, (1.634, 23.8)),
    (1.31066, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.648, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.72537, -4.80075e-02, -2.35996e-02, 9.00756e-02, -2.95967e-01, 2.95482e-01, -3.2188e-02, -1.07695e-01),
    2: (8.40627, -4.74151e-01, 1.5257e-01, 2.28954e-01, -4.12208e-01, 1.93594e-01, -2.8346e-01, 1.96849e-01),
    4: (6.50721, -4.64063e-01, -9.96087e-02, 5.96683e-01, -3.8485e-01, -3.78069e-01, -5.16978e-01, 5.99524e-01),
    5: (-1.0, -5.95479e-02, -2.79607e-01, 7.94571e-01, -1.00587e+00, 2.94602e-01, 2.75226e-01, -2.09722e-01),
    6: (-9.42993, -4.76813e-01, 5.72409e-01, -5.72808e-01, 3.68662e-01, -6.70848e-02, 5.10606e-03, -4.92279e-02),
    7: (-0.553369, -1.5263e-01, 1.93503e-01, -1.57333e-01, 1.11623e-01, 7.51353e-03, -4.15997e-02, 1.21257e-02),
    8: (-6.48301, -8.09597e-02, 2.9459e-02, -7.18998e-03, 6.25853e-04, -4.29792e-06, -2.57778e-05, 5.27492e-06),
    9: (-4.35565, -7.49222e-02, 2.62365e-02, -6.85134e-03, 8.49345e-04, -1.43454e-05, -1.13135e-05, 1.09098e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358475B2/embodiment-4")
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
