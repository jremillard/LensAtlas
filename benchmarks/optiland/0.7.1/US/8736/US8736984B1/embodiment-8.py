"""US8736984B1/embodiment-8: miniature camera lens, 5 elements, 2.34 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.34 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.115, None),  # 1: stop
    (1.105, 0.465, (1.535, 55.7)),
    (4.62, 0.144, None),
    (3.359, 0.24, (1.65, 21.4)),
    (1.721, 0.187, None),  # 5
    (-4.767, 0.354, (1.53, 55.8)),
    (-0.623, 0.036, None),
    (-0.543, 0.24, (1.633, 23.4)),
    (-0.748, 0.065, None),
    (1.085, 0.323, (1.535, 55.7)),  # 10
    (0.551, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.371, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0017076, -3.77e-02, 2.4933e-01, -2.3236e+00, 7.4966e+00, -1.2234e+01, 1.3104e+00, 0.0),
    3: (45.998, -4.4241e-01, -2.5256e-01, -7.677e-01, -2.1088e+00, 6.0719e+00, -8.103e+00, 0.0),
    4: (23.444, -8.9446e-01, -8.9991e-01, 1.5785e+00, -7.2831e+00, 1.4097e+01, -2.0458e+00, 0.0),
    5: (-16.738, -9.2469e-02, -8.0607e-01, -6.7346e-01, 1.2084e+01, -3.4497e+01, 2.9011e+01, 0.0),
    6: (10.598, -1.7665e-01, -1.136e+00, 6.5997e+00, -6.3532e+00, -1.6981e+01, 4.2728e+01, -3.9318e+01),
    7: (-3.0871, 1.542e-01, -8.8788e-01, 3.142e+00, -4.498e+00, 6.2522e+00, -3.6792e+00, 0.0),
    8: (-4.4191, 7.6186e-01, -1.0433e+00, 4.1134e+00, -1.7877e+01, 3.7745e+01, -3.9524e+01, 1.6446e+01),
    9: (-6.8985, -1.9162e-01, 1.9467e+00, -5.278e+00, 8.8275e+00, -8.3709e+00, 3.7281e+00, -5.3551e-01),
    10: (-5.0609, -1.5389e+00, 3.902e+00, -7.8833e+00, 1.098e+01, -8.9532e+00, 3.848e+00, -6.784e-01),
    11: (-4.5964, -6.7458e-01, 1.2759e+00, -1.982e+00, 2.0565e+00, -1.3293e+00, 4.7884e-01, -7.2562e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736984B1/embodiment-8")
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
