"""US10310223B2/embodiment-9: camera lens, 6 elements, 10.14 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.14 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.686, 1.54, (1.535, 55.8)),  # 1
    (34.347, 0.186, None),
    (INF, 0.163, None),  # 3: stop
    (-11.215, 0.363, (1.639, 23.3)),
    (-4.34, 0.104, None),  # 5
    (-35.337, 0.28, (1.66, 20.4)),
    (3.142, 2.773, None),
    (-26.193, 0.732, (1.639, 23.3)),
    (-8.77, 0.032, None),
    (9.855, 0.342, (1.544, 55.9)),  # 10
    (-556.656, 0.196, None),
    (-6.21, 0.35, (1.535, 55.8)),
    (9.575, 0.6, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 1.583, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.014656, -9.5998e-04, 2.0883e-04, -3.8823e-05, -1.4823e-05, 2.2329e-06, 0.0, 0.0),
    2: (-90.0, -3.6922e-03, 3.4614e-03, -1.3235e-03, 2.8182e-04, -2.1825e-05, 0.0, 0.0),
    4: (-89.898, -7.5437e-03, 1.9483e-02, -9.052e-03, 2.4195e-03, -3.3174e-04, 2.1139e-05, 0.0),
    5: (-21.478, 2.8669e-02, -5.5008e-03, 2.3326e-03, -1.2158e-03, 3.309e-04, -2.5592e-05, 0.0),
    6: (90.0, 2.5433e-02, -2.2715e-02, 1.0174e-02, -3.2308e-03, 6.9692e-04, -6.8153e-05, 0.0),
    7: (-0.4408, -2.2266e-02, 1.1786e-02, -3.4264e-03, 1.0127e-03, -2.4616e-05, 0.0, 0.0),
    8: (-90.0, -1.8865e-03, -1.38e-03, -7.4223e-04, 7.9994e-05, -3.154e-06, 0.0, 0.0),
    9: (13.249, -5.6816e-02, 3.5102e-02, -1.6051e-02, 4.5688e-03, -7.9722e-04, 7.3209e-05, -2.2712e-06),
    10: (-90.0, -8.1014e-02, 3.2731e-02, -1.1333e-02, 2.2587e-03, -2.3317e-04, 1.2561e-05, -1.8546e-07),
    11: (90.0, -3.142e-02, 1.5149e-02, -2.2372e-03, -2.771e-04, 1.4028e-04, -1.7116e-05, 6.445e-07),
    12: (5.0805, -4.4107e-02, 3.1597e-02, -6.9997e-03, 9.2855e-04, -7.3078e-05, 2.7954e-06, 1.0354e-08),
    13: (-67.335, -3.3969e-02, 1.3112e-02, -3.0612e-03, 4.4093e-04, -2.922e-05, 1.9056e-06, -1.9328e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-9")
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
