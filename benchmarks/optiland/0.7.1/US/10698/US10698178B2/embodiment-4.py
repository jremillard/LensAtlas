"""US10698178B2/embodiment-4: miniature camera lens, 6 elements, 6.9 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.9 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-100.0, 0.252, (1.614, 26)),  # 1
    (44.547, 0.61, None),
    (INF, -0.6, None),  # 3: stop
    (1.807, 1.081, (1.534, 55.9)),
    (-25.449, 0.01, None),  # 5
    (3.569, 0.316, (1.642, 22.5)),
    (1.809, 0.849, None),
    (INF, 1.277, None),
    (2.727, 0.203, (1.566, 37.4)),
    (1.618, -0.012, None),  # 10
    (INF, 0.731, None),
    (-14.262, 0.567, (1.669, 19.4)),
    (-3.905, 0.056, None),
    (-3.384, 0.28, (1.544, 56)),
    (-13.19, 0.3, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-90.0, -3.2849e-03, 4.5666e-02, -6.8158e-02, 4.9757e-02, -1.9294e-02, 3.8505e-03, -3.0995e-04, 0.0, 0.0),
    2: (90.0, 6.3324e-03, 1.7324e-02, -5.395e-02, 5.2141e-02, -2.3622e-02, 5.2321e-03, -4.5253e-04, 0.0, 0.0),
    4: (-0.46732, 2.1809e-02, -2.3322e-02, -4.6622e-03, 1.8594e-02, -1.1429e-02, 2.9497e-03, -3.4419e-04, 0.0, 0.0),
    5: (90.0, 5.9752e-02, -1.6037e-01, 2.0417e-01, -1.4029e-01, 5.0517e-02, -8.9057e-03, 5.6203e-04, 0.0, 0.0),
    6: (-57.075, 7.942e-02, -2.4377e-01, 3.3241e-01, -2.2017e-01, 7.0819e-02, -8.6767e-03, 0.0, 0.0, 0.0),
    7: (-16.991, 1.98e-01, -3.3168e-01, 4.0518e-01, -2.4236e-01, 5.8996e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-17.975, -2.5088e-01, -3.7616e-02, 8.298e-02, -1.0139e-01, 4.4312e-02, -1.5258e-03, 0.0, 0.0, 0.0),
    10: (-3.8562, -2.541e-01, 9.8782e-02, -3.2605e-02, -2.229e-03, 6.7098e-03, -1.0183e-03, 0.0, 0.0, 0.0),
    12: (-11.384, -1.8974e-02, 3.3808e-02, -7.5657e-02, 1.3974e-01, -1.4897e-01, 9.0479e-02, -3.1421e-02, 5.8095e-03, -4.4215e-04),
    13: (-1.8876, -5.3723e-02, 7.4614e-02, -9.2704e-02, 1.0928e-01, -9.1382e-02, 4.7108e-02, -1.4185e-02, 2.2822e-03, -1.5097e-04),
    14: (-9.1607, -1.2995e-01, 2.636e-01, -2.9186e-01, 1.9401e-01, -8.2897e-02, 2.3054e-02, -3.9874e-03, 3.8484e-04, -1.5724e-05),
    15: (26.066, -1.1937e-01, 2.1848e-01, -2.4378e-01, 1.6081e-01, -6.4927e-02, 1.5981e-02, -2.2895e-03, 1.7046e-04, -4.8766e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698178B2/embodiment-4")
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
