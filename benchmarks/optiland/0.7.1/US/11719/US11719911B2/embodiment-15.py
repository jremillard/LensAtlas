"""US11719911B2/embodiment-15: wide-angle lens, 7 elements, 3.48 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.48 / 2.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.307, 0.522, (1.545, 56.1)),  # 1
    (13.686, 0.112, None),
    (1.993, 0.455, (1.544, 56)),
    (3.049, 0.248, None),
    (INF, 0.1, None),  # 5: stop
    (10.953, 0.913, (1.544, 56)),
    (-2.877, 0.391, None),
    (-15.984, 0.37, (1.669, 19.5)),
    (8.205, 0.141, None),
    (-4.591, 1.13, (1.544, 56)),  # 10
    (-0.904, 0.036, None),
    (3.23, 0.54, (1.566, 37.4)),
    (0.924, 0.556, None),
    (26.789, 0.582, (1.544, 56)),
    (8.339, 0.6, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (6.6734, 1.3351e-01, -9.0615e-02, 5.6091e-02, -2.6044e-02, 8.4239e-03, -1.7553e-03, 2.0729e-04, -1.0394e-05, 0.0, 0.0, 0.0),
    2: (-75.749, 2.5688e-01, -3.4091e-01, 2.9885e-01, -1.8741e-01, 7.8261e-02, -2.0344e-02, 2.9872e-03, -1.9027e-04, 0.0, 0.0, 0.0),
    3: (-3.0843, 1.5117e-01, -3.0819e-01, 2.9398e-01, -1.9826e-01, 8.3314e-02, -1.4486e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (6.7003, -4.2383e-03, -7.3895e-02, 1.4234e-01, -1.9255e-01, 1.5358e-01, -3.2449e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (38.795, -6.9939e-03, -7.5534e-02, 2.2673e-01, -3.8661e-01, 3.0953e-01, -8.8904e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.3215, -8.0696e-02, -1.0528e-01, 3.4743e-01, -6.0338e-01, 5.7405e-01, -2.9091e-01, 6.0233e-02, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.7897e-01, 1.4295e-03, -7.909e-03, 1.1507e-01, -9.7084e-02, 2.0789e-02, 4.7653e-03, -1.8715e-03, 0.0, 0.0, 0.0),
    9: (0.0, -1.558e-01, 1.489e-01, -1.6642e-01, 1.4174e-01, -7.124e-02, 2.0395e-02, -3.1238e-03, 1.99e-04, 0.0, 0.0, 0.0),
    10: (-1.2307, -7.5316e-02, 2.4287e-01, -3.0693e-01, 2.3329e-01, -1.177e-01, 4.0255e-02, -9.0038e-03, 1.1831e-03, -6.8776e-05, 0.0, 0.0),
    11: (-3.5979, -1.5789e-01, 1.6164e-01, -1.2683e-01, 8.1854e-02, -3.837e-02, 1.1606e-02, -2.0688e-03, 1.9484e-04, -7.4106e-06, 0.0, 0.0),
    12: (-25.476, -6.7025e-02, 5.4642e-02, -3.2588e-02, 1.3236e-02, -4.236e-03, 1.0733e-03, -2.0029e-04, 2.5693e-05, -2.1168e-06, 1.0035e-07, -2.0759e-09),
    13: (-5.1088, -6.5531e-02, 3.3743e-02, -1.3909e-02, 3.9829e-03, -8.5814e-04, 1.4411e-04, -1.796e-05, 1.5389e-06, -8.3797e-08, 2.5879e-09, -3.4385e-11),
    14: (29.242, 4.929e-02, -5.2904e-02, 2.0781e-02, -4.8681e-03, 7.7222e-04, -8.5538e-05, 6.5517e-06, -3.3675e-07, 1.1009e-08, -2.0586e-10, 1.669e-12),
    15: (-1.3292, 2.9698e-02, -2.514e-02, 7.4371e-03, -1.1735e-03, 1.0085e-04, -3.323e-06, -1.9839e-07, 2.7025e-08, -1.2848e-09, 2.9781e-11, -2.8052e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11719911B2/embodiment-15")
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
