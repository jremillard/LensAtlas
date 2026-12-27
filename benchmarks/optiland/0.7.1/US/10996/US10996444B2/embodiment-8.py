"""US10996444B2/embodiment-8: wide-angle lens, 8 elements, 0.86 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.86 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.866, 2.812, (1.729, 54.5)),  # 1
    (3.243, 3.226, None),
    (18.358, 0.8, (1.62, 60.3)),
    (2.572, 3.388, None),
    (-8.089, 2.604, (1.847, 23.8)),  # 5
    (-4.979, 2.223, None),
    (INF, 0.242, None),  # 7: stop
    (6.444, 1.09, (1.754, 52.3)),
    (-9.133, 0.16, None),
    (15.48, 2.156, (1.62, 60.3)),  # 10
    (-1.273, 0.01, (1.514, 38.8)),
    (-1.78, 0.6, (1.847, 23.8)),
    (10.558, 0.255, None),
    (3.972, 2.087, (1.62, 60.3)),
    (-2.756, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.499, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.54368, -1.6479e-04, 6.146e-07, -1.2605e-10, 0.0, 0.0),
    2: (-0.79231, -5.5163e-03, 1.0066e-04, -1.1981e-06, 1.895e-09, 0.0),
    3: (3.9338, 3.2578e-04, -5.9296e-06, 2.0501e-07, -6.7748e-10, 0.0),
    4: (-0.8024, 1.2054e-02, 2.3085e-04, 1.2621e-05, 5.4905e-07, 0.0),
    5: (4.8345, -2.499e-03, -2.8682e-05, 3.0112e-05, 0.0, 0.0),
    6: (-1.9522, -5.3885e-04, 4.6533e-06, 7.7893e-06, 0.0, 0.0),
    8: (3.7867, 2.9325e-03, 1.7996e-04, -1.8793e-04, 0.0, 0.0),
    9: (-22.538, 4.1167e-04, 1.5688e-03, -4.7173e-04, 0.0, 0.0),
    10: (69.432, 1.1392e-03, 1.6026e-03, -1.923e-04, 0.0, 0.0),
    11: (-2.0155, -1.66e-02, -2.0068e-02, 8.9476e-04, 0.0, 0.0),
    12: (-0.2838, -4.8647e-02, 1.8265e-03, -2.7716e-04, 0.0, 0.0),
    13: (-20.0, -3.9261e-02, 8.5766e-03, -5.5124e-04, 4.0701e-05, 1.1074e-05),
    14: (-15.773, -3.0605e-03, -7.1276e-03, 2.4394e-03, -2.7732e-04, 0.0),
    15: (-1.7601, 2.6529e-02, -8.9852e-03, 1.503e-03, -1.2342e-04, 4.0567e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12, 8: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10996444B2/embodiment-8")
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
