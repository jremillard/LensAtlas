"""US11106012B2/embodiment-8: wide-angle lens, 6 elements, 1.81 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.81 / 2.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.34, 0.857, (1.544, 56)),  # 1
    (27.747, 0.713, None),
    (-15.282, 0.396, (1.639, 23.5)),
    (-100.0, 0.006, None),
    (INF, 0.039, None),  # 5: stop
    (2.492, 0.536, (1.544, 56)),
    (-1.342, -0.042, None),
    (INF, 0.279, None),
    (3.172, 0.2, (1.669, 19.5)),
    (1.752, 0.496, None),  # 10
    (-1.896, 0.895, (1.544, 56)),
    (-0.705, 0.03, None),
    (1.115, 0.3, (1.669, 19.5)),
    (0.548, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.432, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.9066, 1.4074e-01, -6.5643e-02, 2.9421e-02, -9.3209e-03, 1.9287e-03, -2.3073e-04, 1.1992e-05),
    2: (-90.0, 2.0596e-01, 7.2316e-02, -3.7682e-01, 8.098e-01, -8.4726e-01, 4.9207e-01, -1.1331e-01),
    3: (90.0, -5.2914e-02, -2.1151e-01, 2.7585e-01, 9.8525e-01, -9.0431e+00, 2.0981e+01, -1.6638e+01),
    4: (90.0, 6.8922e-03, -2.7346e-01, 1.3709e+00, -1.5367e+01, 1.0196e+02, -3.2451e+02, 4.0124e+02),
    6: (12.038, -2.9422e-02, -2.2391e-01, -1.995e+00, 1.4573e+01, -6.0728e+01, 1.2821e+02, -1.1974e+02),
    7: (-0.10778, 2.2538e-02, -1.4149e-01, 2.329e-01, 2.1332e+00, -1.504e+01, 3.1405e+01, -2.424e+01),
    9: (-5.4449, -2.5997e-01, -1.5675e-01, 2.5223e-01, 3.8222e-01, -2.3973e+00, 3.0966e+00, -1.6189e+00),
    10: (-1.3521, -1.7431e-01, -1.7022e-01, 6.9699e-01, -1.0485e+00, 8.423e-01, -3.4848e-01, 5.7509e-02),
    11: (0.52935, 2.108e-01, -2.6321e-01, 4.3433e-01, -3.881e-01, 1.9447e-01, -5.1441e-02, 5.7623e-03),
    12: (-1.4978, 3.5411e-01, -6.6233e-01, 6.5807e-01, -3.3433e-01, 8.4745e-02, -7.9801e-03, -1.5523e-04),
    13: (-17.155, -4.4889e-02, -2.6792e-01, 2.9565e-01, -1.613e-01, 4.8166e-02, -7.315e-03, 4.4014e-04),
    14: (-4.774, -1.5287e-01, 5.5309e-02, -6.5822e-03, -4.0621e-03, 1.8735e-03, -3.2444e-04, 2.1145e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106012B2/embodiment-8")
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
