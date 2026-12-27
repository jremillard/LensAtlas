"""US8441744B2/embodiment-3: miniature camera lens, 4 elements, 3.88 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.88 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.79993, 0.404, (1.544, 55.9)),  # 1
    (-12.3509, -0.044, None),
    (INF, 0.074, None),  # 3: stop
    (-39.2619, 0.311, (1.544, 55.9)),
    (-5.8585, 0.358, None),  # 5
    (-1.12141, 0.676, (1.634, 23.8)),
    (-2.14456, 0.591, None),
    (1.91311, 0.861, (1.53, 55.8)),
    (1.59664, 1.0, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.179, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.91005, -3.43741e-02, -1.30667e-01, -6.89615e-02, -6.40978e-01, 2.02121e-01, 1.84931e-01, 8.55827e-01),
    2: (1.0, -3.11504e-01, -2.33894e-02, 5.21859e-01, -5.42902e-01, -2.9542e-01, 1.04819e+00, 1.98897e-01),
    4: (-1.0, -2.68188e-01, 2.13812e-01, 4.88961e-01, 3.58591e-02, -1.50981e-01, -2.36859e-01, 6.09777e-01),
    5: (-1.0, -1.81235e-01, 5.0272e-03, 2.78699e-01, -7.04995e-01, 4.41155e-01, 4.089e-01, -2.11018e-01),
    6: (-4.74852, -5.68116e-01, 6.49653e-01, -3.58433e-01, 1.80189e-01, -4.34835e-01, 3.35124e-01, -3.37392e-01),
    7: (-0.243793, -1.31533e-01, 2.73922e-01, -1.11314e-01, 8.23009e-02, -1.39056e-02, -3.21256e-02, 1.26596e-02),
    8: (-9.84519, -1.43841e-01, 5.47163e-02, -9.65635e-03, 5.0869e-04, -5.13168e-05, -1.26764e-04, 4.11675e-05),
    9: (-5.99125, -8.26774e-02, 2.46484e-02, -5.60482e-03, 6.05392e-04, -9.72147e-06, -4.51335e-06, -1.0122e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441744B2/embodiment-3")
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
