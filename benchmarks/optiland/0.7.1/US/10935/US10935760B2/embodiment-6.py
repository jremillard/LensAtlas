"""US10935760B2/embodiment-6: miniature camera lens, 7 elements, 4.68 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.68 / 1.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.501, None),  # 1: stop
    (2.088, 0.703, (1.544, 55.9)),
    (5.947, 0.173, None),
    (-8.356, 0.24, (1.68, 18.4)),
    (854.663, 0.046, None),  # 5
    (2.458, 0.366, (1.544, 55.9)),
    (4.04, 0.132, None),
    (15.091, 0.3, (1.634, 23.8)),
    (8.382, 0.373, None),
    (4.235, 0.353, (1.639, 23.5)),  # 10
    (3.766, 0.241, None),
    (-23.137, 1.081, (1.544, 55.9)),
    (-1.39, 0.289, None),
    (-4.686, 0.637, (1.544, 55.9)),
    (1.695, 0.6, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.216, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.42701, -9.4868e-03, 2.3836e-03, -8.5959e-03, 1.0695e-02, -9.6081e-03, 4.66e-03, -1.0013e-03),
    3: (9.059, -3.5392e-02, -2.1352e-02, 2.4939e-02, -2.0289e-02, 1.3594e-02, -5.6846e-03, 9.3851e-04),
    4: (-6.614, 1.3899e-02, -5.4743e-02, 6.2681e-02, -3.0772e-02, 6.1228e-03, 0.0, 0.0),
    5: (-1.0, -2.7285e-02, -2.3561e-03, 2.4339e-02, -1.7337e-02, 4.321e-03, 0.0, 0.0),
    6: (-18.306, 2.3143e-02, -1.4478e-01, 1.3059e-01, -1.1561e-01, 8.0642e-02, -3.0804e-02, 4.7272e-03),
    7: (-9.2599, -3.1245e-02, -5.2772e-02, -5.9469e-02, 1.2496e-01, -7.515e-02, 1.8788e-02, -1.6205e-03),
    8: (-50.0, 1.8818e-02, -1.8724e-02, -2.9433e-02, 5.7957e-02, -3.8771e-02, 9.8899e-03, -7.7154e-04),
    9: (-21.703, 4.3639e-02, -4.4436e-02, 1.0678e-01, -1.1956e-01, 6.6842e-02, -1.9485e-02, 2.4236e-03),
    10: (-2.1252, -3.181e-02, -7.5424e-02, 9.6087e-02, -5.4547e-02, 1.4272e-02, -6.3726e-04, -2.9218e-04),
    11: (1.4374, 1.087e-02, -1.2323e-01, 1.2148e-01, -6.7432e-02, 2.1297e-02, -3.5034e-03, 2.3139e-04),
    12: (-45.332, 7.2109e-02, -5.6733e-02, 2.0146e-02, -7.0233e-04, -2.5331e-03, 8.3055e-04, -7.9612e-05),
    13: (-3.5471, 4.0408e-02, -3.1065e-02, 7.9877e-03, 1.2954e-03, -1.0448e-03, 1.8893e-04, -1.144e-05),
    14: (0.88483, 3.0456e-02, -4.6742e-02, 1.7816e-02, -3.0627e-03, 2.7565e-04, -1.2575e-05, 2.2723e-07),
    15: (-7.8717, -2.5657e-02, 5.1107e-03, -1.2856e-03, 2.5232e-04, -3.3353e-05, 2.3505e-06, -6.4204e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-6")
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
