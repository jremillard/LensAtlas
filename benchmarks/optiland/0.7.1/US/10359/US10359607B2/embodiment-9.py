"""US10359607B2/embodiment-9: wide-angle lens, 5 elements, 3.08 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.08 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.844, 0.261, (1.66, 20.4)),  # 1
    (1.589, 0.347, None),
    (INF, 0.089, None),  # 3: stop
    (6.26, 0.639, (1.544, 56)),
    (-2.051, -0.031, None),  # 5
    (INF, 0.3, None),
    (-100.0, 0.25, (1.669, 19.5)),
    (5.622, 0.308, None),
    (-2.617, 0.89, (1.544, 56)),
    (-0.951, 0.578, None),  # 10
    (-17.098, 0.599, (1.559, 40.4)),
    (1.413, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.399, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-18.319, 4.7267e-01, -6.5765e-01, 1.3272e+00, -1.936e+00, 1.9476e+00, -1.1216e+00, 2.0674e-01),
    2: (-1.1137, 2.7372e-01, 1.1372e-01, 3.8318e-01, -2.5813e+00, 1.1377e+01, -2.0147e+01, 1.3793e+01),
    4: (8.7399, -3.1697e-02, 2.9586e-01, -2.2565e+00, 8.9185e+00, -1.9832e+01, 2.2593e+01, -9.9267e+00),
    5: (3.0765, -1.6745e-01, -1.5018e-01, 1.8407e+00, -6.4508e+00, 1.2013e+01, -1.19e+01, 4.9416e+00),
    7: (0.0, -6.0923e-01, 3.6588e-01, -4.5766e-01, 2.4222e+00, -4.5693e+00, 3.545e+00, -9.6328e-01),
    8: (-15.985, -3.9214e-01, 1.1787e-01, 2.2967e-01, -7.7093e-02, -1.406e-01, 6.3936e-02, 5.8149e-03),
    9: (-3.1731, 6.088e-02, -2.1053e-01, 1.2598e-02, 3.3256e-01, -3.171e-01, 1.1272e-01, -1.4451e-02),
    10: (-1.4453, 6.4124e-02, -1.1934e-01, 2.3761e-02, 8.6615e-02, -1.1115e-01, 5.8285e-02, -1.0758e-02),
    11: (18.972, 2.7722e-02, -2.2042e-01, 2.1524e-01, -1.1417e-01, 3.2718e-02, -4.5633e-03, 2.3585e-04),
    12: (-1.2441, -1.9201e-01, 7.6485e-02, -2.0349e-02, 3.3451e-03, -3.2815e-04, 1.7333e-05, -3.6316e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10359607B2/embodiment-9")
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
