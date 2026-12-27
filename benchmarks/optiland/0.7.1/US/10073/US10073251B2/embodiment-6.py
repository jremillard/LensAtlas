"""US10073251B2/embodiment-6: miniature camera lens, 6 elements, 3.88 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.88 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.743, 0.705, (1.545, 56)),  # 1
    (-8.494, 0.035, None),
    (-5.661, 0.31, (1.66, 20.4)),
    (151.119, 0.228, None),
    (INF, 0.406, None),  # 5: stop
    (8.404, 0.32, (1.66, 20.4)),
    (4.894, 0.201, None),
    (-4.284, 0.33, (1.584, 28.2)),
    (-6.025, 0.048, None),
    (1.217, 0.34, (1.544, 55.9)),  # 10
    (1.597, 0.399, None),
    (-8.291, 0.555, (1.544, 55.9)),
    (3.913, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.205, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.45382, -8.1627e-03, 7.9195e-03, -4.404e-02, 6.0314e-02, -5.3293e-02, 1.4414e-02, 0.0),
    2: (-90.0, -5.9576e-02, 1.4421e-01, -2.3977e-01, 2.0433e-01, -9.1395e-02, 1.651e-02, 0.0),
    3: (1.9958, -1.1916e-02, 1.3898e-01, -2.4349e-01, 2.3692e-01, -1.1079e-01, 2.1109e-02, 0.0),
    4: (-90.0, -9.3985e-03, 6.5215e-03, -6.5188e-03, 4.3991e-03, -1.35e-03, 0.0, 0.0),
    6: (-16.805, -1.5359e-01, -9.9244e-02, 3.1238e-01, -3.5031e-01, 1.8461e-01, 0.0, 0.0),
    7: (5.2031, -2.0535e-02, -4.7042e-01, 7.2028e-01, -6.4004e-01, 2.6838e-01, 0.0, 0.0),
    8: (-0.30507, 5.1961e-01, -9.4847e-01, 8.0282e-01, -1.6635e-01, -4.8211e-01, 4.0437e-01, -9.0955e-02),
    9: (-2.1357, 1.1583e-02, 1.0389e-01, -1.1841e-01, 3.7899e-02, 6.3462e-04, -1.7684e-03, 0.0),
    10: (-0.99968, -5.3595e-01, 5.4402e-01, -7.5407e-01, 6.837e-01, -3.3622e-01, 8.3926e-02, -8.373e-03),
    11: (-0.66866, -1.8029e-01, -4.8703e-03, 5.6797e-02, -3.7897e-02, 1.0774e-02, -1.3927e-03, 6.7061e-05),
    12: (4.4514, -1.5181e-01, 2.4606e-01, -1.5437e-01, 5.0161e-02, -8.964e-03, 8.421e-04, -3.2653e-05),
    13: (-1.8444, -1.639e-01, 1.2322e-01, -6.3668e-02, 1.9693e-02, -3.5393e-03, 3.4204e-04, -1.3671e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073251B2/embodiment-6")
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
