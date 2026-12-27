"""US9335522B2/embodiment-7: wide-angle lens, 6 elements, 2.77 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.77 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.07, None),  # 1: stop
    (2.13, 0.305, (1.544, 55.9)),
    (4.429, 0.105, None),
    (2.668, 0.275, (1.544, 55.9)),
    (3.107, 0.211, None),  # 5
    (-57.646, 0.566, (1.544, 55.9)),
    (-1.489, 0.288, None),
    (-0.509, 0.297, (1.639, 23.5)),
    (-1.168, 0.05, None),
    (1.743, 0.479, (1.544, 55.9)),  # 10
    (-7.166, 0.05, None),
    (0.865, 0.35, (1.544, 55.9)),
    (0.769, 0.8, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.336, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.039287, -6.0535e-02, 4.4784e-02, -2.2765e-01, 0.0, 0.0, 0.0, 0.0),
    3: (25.862, -2.9398e-01, 1.337e-02, -1.6745e-01, 0.0, 0.0, 0.0, 0.0),
    4: (-16.294, -2.6584e-01, 6.6014e-02, -3.8208e-01, 5.2279e-01, 0.0, 0.0, 0.0),
    5: (-6.5803, -2.0782e-01, -2.5255e-02, -3.2714e-01, 7.2621e-01, -5.1072e-01, 0.0, 0.0),
    6: (90.0, -1.2538e-01, -2.2259e-01, 7.0051e-01, -2.6224e+00, 3.5813e+00, -1.7273e+00, 0.0),
    7: (0.99535, -1.7933e-03, -1.852e-01, 3.6969e-01, -5.3779e-01, 2.8523e-02, 3.3421e-01, 0.0),
    8: (-1.2474, 5.5187e-01, -1.6732e+00, 3.2554e+00, -4.4593e+00, 3.4673e+00, -1.028e+00, 0.0),
    9: (-1.117, -2.7048e-02, 7.9046e-02, -1.3649e-01, 1.7069e-01, -9.1841e-02, 2.0284e-02, 0.0),
    10: (-13.111, 1.3394e-01, -7.475e-02, 4.9322e-03, 3.3851e-03, -6.984e-04, 1.8911e-05, 0.0),
    11: (-0.83031, 3.3096e-01, -2.1194e-01, 5.3154e-02, -2.9782e-03, -8.9645e-04, 1.1009e-04, 0.0),
    12: (-3.3965, -2.9191e-02, -8.6531e-02, 3.2336e-02, 4.1867e-03, -3.9893e-03, 7.171e-04, -4.2043e-05),
    13: (-2.9169, -4.4299e-02, -6.4406e-02, 4.8297e-02, -1.5294e-02, 2.57e-03, -2.26e-04, 8.2594e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335522B2/embodiment-7")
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
