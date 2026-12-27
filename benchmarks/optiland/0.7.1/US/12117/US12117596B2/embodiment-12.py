"""US12117596B2/embodiment-12: wide-angle lens, 5 elements, 2.68 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.68 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (2.123, 0.736, (1.544, 56)),
    (-7.662, 0.034, None),
    (INF, 0.124, None),
    (30.357, 0.2, (1.634, 23.8)),  # 5
    (9.792, 0.24, None),
    (-1.989, 0.202, (1.583, 30.2)),
    (94.611, 0.103, None),
    (2.348, 0.781, (1.544, 56)),
    (-1.024, 0.125, None),  # 10
    (2.703, 0.413, (1.544, 56)),
    (0.68, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-27.864, 2.9633e-01, -9.5178e-01, 2.0993e+00, -4.4885e+00, 7.4431e+00, -7.0682e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -3.4453e-01, -4.4424e-01, 1.3364e+00, -7.337e-01, -1.0436e+00, 1.3759e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.0046e-01, -1.1571e+00, 1.432e+00, 5.4209e+00, -1.1641e+01, 6.6358e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (92.339, 2.7189e-01, -2.1535e+00, 6.6007e+00, -1.1373e+01, 1.2304e+01, -7.8976e+00, 2.2901e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.86826, 7.7868e-01, -3.4541e+00, 9.6145e+00, -1.577e+01, 1.4798e+01, -7.2813e+00, 1.4176e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-1.0, 3.6162e-01, -2.2824e+00, 4.4862e+00, -4.5584e+00, 2.2145e+00, -2.7363e-01, -7.1699e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.47491, -1.2724e-02, 2.475e-01, -1.8007e+00, 4.5977e+00, -6.638e+00, 6.1441e+00, -3.7825e+00, 1.5371e+00, -3.9469e-01, 5.7851e-02, -3.6808e-03, 0.0),
    10: (-0.99536, 4.2934e-01, -9.8864e-01, 3.2146e+00, -7.273e+00, 1.0389e+01, -9.5229e+00, 5.7597e+00, -2.3301e+00, 6.2505e-01, -1.068e-01, 1.0527e-02, -4.5561e-04),
    11: (0.0, -3.598e-01, -2.4857e-01, 7.4897e-01, -1.002e+00, 1.0195e+00, -7.3591e-01, 3.6054e-01, -1.1883e-01, 2.5972e-02, -3.6104e-03, 2.8881e-04, -1.0112e-05),
    12: (-0.98166, -9.7757e-01, 1.0981e+00, -1.069e+00, 8.2831e-01, -4.8846e-01, 2.1288e-01, -6.7099e-02, 1.4966e-02, -2.2902e-03, 2.2786e-04, -1.3244e-05, 3.4068e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12117596B2/embodiment-12")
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
