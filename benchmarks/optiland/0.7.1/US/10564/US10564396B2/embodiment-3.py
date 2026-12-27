"""US10564396B2/embodiment-3: wide-angle lens, 5 elements, 1.95 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 1.95 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (4.355, 0.239, (1.544, 56)),
    (1.206, 0.431, None),
    (INF, 0.015, None),  # 4: stop
    (7.801, 0.586, (1.544, 56)),  # 5
    (-0.962, 0.034, None),
    (2.82, 0.232, (1.661, 20.4)),
    (1.31, 0.126, None),
    (15.368, 0.876, (1.544, 56)),
    (-1.234, 0.51, None),  # 10
    (3.532, 0.57, (1.661, 20.4)),
    (1.034, 0.435, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.211, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (9.6723, 4.3859e-01, -5.0774e-01, 5.3947e-01, -3.177e-01, -1.252e-01, 1.2916e-01),
    3: (2.8918, 6.467e-01, -4.5381e-01, 1.9094e+00, -9.8293e+00, 4.3193e+01, -7.5158e+01),
    5: (-23.749, -4.6974e-02, -3.3845e-01, 2.5027e-01, -3.5298e+00, 5.1526e+00, -1.6906e+00),
    6: (-2.1456, -2.1751e-01, -3.4902e-01, 2.0335e+00, -1.1937e+01, 2.4954e+01, -2.0731e+01),
    7: (7.2938, -4.7478e-01, 9.7155e-01, -2.106e+00, 1.8556e+00, -3.8427e-02, -5.0287e-01),
    8: (-6.9348, -1.8694e-01, 6.1261e-01, -1.0486e+00, 8.6798e-01, -2.727e-01, 3.366e-03),
    9: (77.717, 1.3915e-01, -2.2566e-01, 6.7755e-01, -1.0352e+00, 7.5831e-01, -2.1487e-01),
    10: (-0.91395, -6.4427e-02, 1.6803e-01, -9.2834e-02, -1.3955e-01, 2.5958e-01, -9.4437e-02),
    11: (-70.293, -4.5703e-01, 2.5625e-01, -1.2547e-01, 1.8339e-02, -5.1094e-02, 3.1348e-02),
    12: (-7.1893, -2.0361e-01, 1.4559e-01, -7.5488e-02, 2.2465e-02, -3.866e-03, 3.05e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10564396B2/embodiment-3")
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
