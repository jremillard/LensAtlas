"""US10324272B2/embodiment-10: miniature camera lens, 7 elements, 6.21 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.21 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.755, 1.142, (1.535, 56.3)),  # 1
    (13.085, 0.088, None),
    (INF, 0.05, None),  # 3: stop
    (10.1, 0.22, (1.66, 20.4)),
    (3.283, 0.387, None),  # 5
    (9.417, 0.478, (1.544, 56)),
    (11.466, 0.384, None),
    (-12.319, 0.674, (1.639, 23.5)),
    (-17.93, 0.05, None),
    (-520.65, 0.74, (1.639, 23.5)),  # 10
    (-7783.993, 0.779, None),
    (8.299, 0.22, (1.544, 56)),
    (2.266, 0.166, None),
    (24.244, 0.499, (1.639, 23.5)),
    (-22.977, 0.25, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.104, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.10746, 8.0837e-03, -7.4965e-03, 1.5014e-02, -8.8719e-03, 2.8427e-03, -1.4445e-04, 0.0),
    2: (81.928, -7.325e-03, 5.734e-03, 2.0422e-01, -3.3161e-01, 2.0592e-01, -5.0563e-02, 0.0),
    4: (89.95, -9.8844e-02, 2.0339e-01, 1.2747e-01, -5.7272e-01, 4.8812e-01, -1.5878e-01, 0.0),
    5: (-5.1425, -5.6663e-02, 2.7957e-01, -7.0137e-02, -1.5037e-01, 7.8052e-02, 2.0227e-07, 0.0),
    6: (-75.952, -1.988e-02, 7.1989e-02, 1.2662e-01, -2.3354e-01, 1.5366e-01, -3.9685e-02, 0.0),
    7: (-89.999, -2.9322e-02, 4.2572e-02, 7.2625e-02, -1.1685e-01, 8.4308e-02, -2.4006e-02, 0.0),
    8: (62.234, -4.4123e-02, 6.7415e-03, 9.5942e-03, 8.3292e-04, -4.9264e-09, 0.0, 0.0),
    9: (3.7124, 1.3692e-02, 2.0696e-03, 6.3897e-04, 5.6208e-04, 5.3827e-06, 0.0, 0.0),
    10: (90.0, 1.4749e-02, 3.0456e-03, -2.0002e-04, -4.8659e-04, 5.1749e-05, 0.0, 0.0),
    11: (-53.178, -2.1548e-02, 1.0547e-03, 1.2468e-03, -1.6777e-04, 3.9811e-05, 0.0, 0.0),
    12: (-11.696, -1.8381e-01, -3.8719e-02, 7.6968e-02, -3.5713e-02, 3.2678e-03, 1.7015e-03, -3.0176e-04),
    13: (-1.8396, -2.1116e-01, 3.6343e-02, 3.1849e-02, -2.7417e-02, 8.8469e-03, -1.3738e-03, 8.799e-05),
    14: (34.255, -9.7854e-02, 9.5944e-02, -4.9143e-02, 1.3954e-02, -2.334e-03, 2.2377e-04, -9.5428e-06),
    15: (-89.067, -7.0875e-02, 6.9284e-02, -3.2102e-02, 8.0688e-03, -1.1661e-03, 9.2322e-05, -3.0387e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10324272B2/embodiment-10")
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
