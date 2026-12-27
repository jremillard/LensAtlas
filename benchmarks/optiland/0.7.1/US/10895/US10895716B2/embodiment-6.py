"""US10895716B2/embodiment-6: miniature camera lens, 6 elements, 6.2 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.2 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (1.71, 0.975, (1.536, 56.1)),
    (98.966, 0.033, None),
    (6.865, 0.22, (1.657, 18.7)),
    (2.592, 0.427, None),  # 5
    (5.273, 0.459, (1.567, 28.2)),
    (7.295, 0.184, None),
    (INF, 0.507, None),
    (-6.165, 0.305, (1.657, 18.7)),
    (-4.78, 0.035, None),  # 10
    (-5.06, 0.25, (1.617, 23.5)),
    (100.0, 1.063, None),
    (-5.089, 0.448, (1.657, 18.7)),
    (100.0, 0.28, None),
    (INF, 0.21, (1.508, 64.2)),  # 15
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.28406, 2.7337e-03, 1.2331e-03, -7.5308e-03, 4.5275e-03, -1.9991e-03, 2.2936e-04, 0.0, 0.0, 0.0),
    3: (90.0, -1.5884e-01, 2.5022e-01, -1.7147e-01, 5.1716e-02, -3.9104e-03, -7.4734e-04, 0.0, 0.0, 0.0),
    4: (-89.721, -1.5438e-01, 2.7101e-01, -7.53e-02, -7.1612e-02, 5.3627e-02, -1.0637e-02, 0.0, 0.0, 0.0),
    5: (-7.2971, 8.6954e-04, 1.4122e-01, -2.8115e-03, 4.1264e-02, -5.563e-02, 1.0543e-02, 0.0, 0.0, 0.0),
    6: (16.442, -2.9431e-02, 5.0717e-02, 4.6773e-02, -1.6348e-02, -1.5705e-02, 9.2633e-03, 0.0, 0.0, 0.0),
    7: (24.552, -6.1922e-02, 6.0851e-03, 6.9996e-02, -8.9916e-02, 4.5211e-02, -6.3122e-03, 0.0, 0.0, 0.0),
    9: (28.143, -1.9934e-01, 1.0247e-01, -1.3672e+00, 4.3185e+00, -6.8613e+00, 5.2142e+00, -1.4837e+00, 0.0, 0.0),
    10: (13.043, -3.0767e-01, 1.269e-01, 5.984e-01, -1.5275e+00, 1.3437e+00, -4.6812e-01, 5.3324e-02, 0.0, 0.0),
    11: (-1.0283, -3.3013e-01, 5.2391e-01, 1.8143e-01, -1.5456e+00, 1.298e+00, 4.8348e-01, -1.2762e+00, 6.9548e-01, -1.3024e-01),
    12: (-90.0, -1.0964e-01, 3.2569e-01, -5.1588e-01, 4.3337e-01, -2.0774e-01, 5.6546e-02, -7.9379e-03, 3.9834e-04, 0.0),
    13: (-90.0, -2.1912e-01, 2.98e-01, -3.1063e-01, 2.2886e-01, -1.1483e-01, 3.7829e-02, -7.7445e-03, 8.8991e-04, -4.3835e-05),
    14: (7.6602, -1.703e-01, 1.8889e-01, -1.6383e-01, 9.6499e-02, -3.8568e-02, 1.0281e-02, -1.7587e-03, 1.7578e-04, -7.8114e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-6")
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
