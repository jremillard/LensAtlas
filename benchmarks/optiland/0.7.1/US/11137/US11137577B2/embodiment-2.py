"""US11137577B2/embodiment-2: miniature camera lens, 5 elements, 6.81 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.81 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.665, None),  # 1: stop
    (1.57, 0.958, (1.545, 56.1)),
    (12.493, 0.184, None),
    (23.199, 0.2, (1.639, 23.2)),
    (3.051, 0.515, None),  # 5
    (9.971, 0.301, (1.669, 19.4)),
    (9.247, 1.614, None),
    (-7.695, 0.284, (1.544, 56)),
    (3.389, 0.081, None),
    (20.078, 0.947, (1.642, 22.5)),  # 10
    (-32.045, 0.126, None),
    (INF, 0.28, (1.669, 19.4)),
    (INF, 0.25, None),
    (INF, 0.08, (1.517, 64.2)),
    (INF, 0.169, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15253, 1.3513e-03, 1.0817e-02, -5.2369e-03, 1.7148e-03, 1.8382e-03, 0.0, 0.0),
    3: (29.794, -3.6803e-02, 5.9948e-02, 2.6342e-03, -2.8048e-02, 1.9169e-02, -8.6728e-03, 0.0),
    4: (90.0, -1.089e-01, 1.8246e-01, 1.2834e-01, -4.3767e-01, 3.1989e-01, -8.847e-02, 0.0),
    5: (-4.01, -3.8928e-02, 1.7866e-01, 2.0263e-01, -4.5447e-01, 2.1913e-01, 0.0, 0.0),
    6: (-3.3223, -1.7583e-03, 5.3294e-02, 1.7139e-01, -3.3167e-01, 2.4837e-01, -7.4194e-02, 0.0),
    7: (44.431, -3.9192e-03, 1.7962e-01, -2.4573e-01, 2.9949e-01, -1.8979e-01, 4.1144e-02, 0.0),
    8: (-27.492, -1.7792e-01, 2.5534e-02, 5.0745e-03, 2.7796e-02, -2.527e-02, 8.0169e-03, -8.9682e-04),
    9: (0.4216, -2.1398e-01, 1.1218e-01, -4.5236e-02, 1.5484e-02, -3.9825e-03, 5.8362e-04, -3.5377e-05),
    10: (49.33, -7.5039e-02, 8.305e-02, -4.2888e-02, 1.1767e-02, -1.6559e-03, 8.17e-05, 1.93e-06),
    11: (64.977, 4.8157e-03, -1.0067e-01, 9.1845e-02, -3.6632e-02, 7.6442e-03, -8.2933e-04, 3.7086e-05),
    12: (0.0, 7.5135e-02, -1.4281e-01, 8.2236e-02, -2.319e-02, 3.4364e-03, -2.5766e-04, 7.7441e-06),
    13: (0.0, -1.318e-02, -1.5139e-03, 3.8853e-04, -2.6921e-05, 8.7007e-07, -1.3807e-08, 8.857e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-2")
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
