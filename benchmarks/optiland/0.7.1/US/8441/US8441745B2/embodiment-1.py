"""US8441745B2/embodiment-1: miniature camera lens, 4 elements, 1.34 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.34 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.7809, 0.638, (1.544, 55.9)),  # 1
    (8.3899, 0.356, None),
    (INF, 0.054, None),  # 3: stop
    (-0.91334, 0.363, (1.544, 55.9)),
    (-0.96334, 0.035, None),  # 5
    (1.1631, 0.841, (1.544, 55.9)),
    (-0.44914, 0.128, None),
    (-0.28192, 0.267, (1.634, 23.8)),
    (-0.65109, 0.4, None),
    (INF, 0.4, (1.516, 64.1)),  # 10
    (INF, 0.424, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 3.33566e-01, -2.63127e-01, 1.74632e-01, -4.92521e-02, 0.0, 0.0),
    2: (-32.324, 9.24106e-01, -1.69371e+00, 4.06471e+00, -5.90357e+00, 0.0, 0.0),
    4: (2.69685, 6.27396e-02, -2.58577e+00, 7.91749e+01, -8.5944e+02, -4.83399e-08, -3.55905e-08),
    5: (1.83465, -1.72933e+00, 1.39972e+01, -4.95475e+01, 5.30589e+01, -4.66172e-08, -3.4831e-08),
    6: (-35.2711, 4.40605e-01, -6.12107e-01, 8.14502e-01, -2.40426e-01, 0.0, 0.0),
    7: (-2.85653, -8.58778e-01, 1.58898e+00, -6.1768e-01, 7.95198e-01, 0.0, 0.0),
    8: (-2.03259, 5.02242e-01, -8.45251e-01, 1.22365e+00, -6.57895e-01, 0.0, 0.0),
    9: (-3.54738, 1.0724e+00, -1.28394e+00, 7.79848e-01, -2.35826e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441745B2/embodiment-1")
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
