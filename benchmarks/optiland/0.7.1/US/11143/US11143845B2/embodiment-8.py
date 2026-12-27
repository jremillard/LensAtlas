"""US11143845B2/embodiment-8: miniature camera lens, 7 elements, 6 mm, f/2.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 6 / 2.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.68, None),  # 1
    (1.795, 0.968, (1.542, 62.9)),
    (4.69, 0.196, None),
    (-165.886, 0.2, (1.679, 18.4)),
    (5.954, 0.18, None),  # 5
    (INF, -0.083, None),  # 6: stop
    (3.224, 0.436, (1.566, 37.4)),
    (8.67, 0.422, None),
    (-284.832, 0.277, (1.669, 19.4)),
    (-167.507, 0.441, None),  # 10
    (-200.0, 0.354, (1.582, 30.2)),
    (16.741, 0.492, None),
    (-25.461, 0.742, (1.639, 23.2)),
    (-16.497, 0.242, None),
    (-4.729, 0.54, (1.544, 56)),  # 15
    (13.906, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.375, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.18815, -7.8341e-03, 1.3141e-02, -3.2725e-02, 3.7919e-02, -2.5265e-02, 8.7345e-03, -1.2728e-03, 0.0, 0.0),
    3: (5.3776, 2.979e-03, -7.3495e-03, 1.7386e-02, -2.8627e-02, 2.0005e-02, -4.7095e-03, 0.0, 0.0, 0.0),
    4: (-90.0, 4.4083e-03, 5.027e-02, -5.7568e-02, 3.7526e-02, -8.4225e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-34.402, -4.1564e-02, 1.3408e-01, -1.2343e-01, 7.8395e-02, -2.6612e-02, 1.1274e-02, -4.0004e-03, 0.0, 0.0),
    7: (-1.6925, -9.3834e-02, 8.1001e-02, -5.8928e-03, -7.6968e-02, 9.0973e-02, -3.8967e-02, 5.3281e-03, 0.0, 0.0),
    8: (27.645, -4.1022e-02, 7.1917e-03, -3.3637e-02, 5.9511e-02, -5.5136e-02, 2.4071e-02, -3.77e-03, 0.0, 0.0),
    9: (10.0, -2.4887e-02, -2.6631e-01, 5.674e-01, -7.652e-01, 5.6884e-01, -2.1807e-01, 3.2977e-02, 0.0, 0.0),
    10: (-0.000000000039884, -1.4788e-02, -1.742e-01, 2.6171e-01, -2.4406e-01, 1.2597e-01, -3.0862e-02, 2.7698e-03, 0.0, 0.0),
    11: (90.0, 8.4458e-03, -9.4988e-02, 6.3465e-02, -3.0253e-02, 7.8916e-03, -8.4863e-04, 2.2127e-05, 0.0, 0.0),
    12: (-5.664, 1.6629e-02, -5.676e-02, 3.0922e-02, -8.6461e-03, 1.3738e-03, -1.1661e-04, 3.9089e-06, 0.0, 0.0),
    13: (60.682, -4.7741e-02, 1.8098e-02, -2.5655e-02, 1.4735e-02, -4.0534e-03, 6.2053e-04, -5.4473e-05, 2.5579e-06, -4.9239e-08),
    14: (5.6452, -4.3695e-02, 1.5761e-02, -1.305e-02, 6.4825e-03, -1.8751e-03, 3.2815e-04, -3.3688e-05, 1.8463e-06, -4.1413e-08),
    15: (-1.1845, -3.5471e-02, 2.3628e-02, -7.3942e-03, 1.434e-03, -1.7882e-04, 1.4333e-05, -7.1285e-07, 1.9988e-08, -2.4107e-10),
    16: (-28.734, -4.3192e-02, 1.9108e-02, -5.2691e-03, 8.6045e-04, -8.7224e-05, 5.4368e-06, -1.951e-07, 3.4541e-09, -1.9286e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11143845B2/embodiment-8")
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
