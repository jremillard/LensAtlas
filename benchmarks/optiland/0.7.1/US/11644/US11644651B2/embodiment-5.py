"""US11644651B2/embodiment-5: telephoto lens, 8 elements, 10.04 mm, f/4.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 10.04 / 4.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.854, None),  # 1
    (4.048, 1.9, (1.545, 56.1)),
    (-7.04, 0.073, None),
    (-15.563, 0.306, (1.669, 19.5)),
    (21.131, 0.121, None),  # 5
    (-3.329, 0.3, (1.544, 56)),
    (30.163, 0.523, None),
    (18.765, 1.9, (1.669, 19.5)),
    (-5.3, -0.075, None),
    (INF, 0.127, None),  # 10: stop
    (-4.716, 1.9, (1.669, 19.5)),
    (-7.913, 1.011, None),
    (-8.675, 1.9, (1.669, 19.5)),
    (9.545, 0.03, None),
    (4.294, 1.9, (1.544, 56)),  # 15
    (-2.896, 1.625, None),
    (-1.311, 0.318, (1.544, 56)),
    (-2.816, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.995, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.55813, 1.4138e-03, 5.4871e-05, 3.7883e-06, 4.9914e-07, 9.4446e-08, 0.0, 0.0),
    3: (-38.152, 4.4387e-04, -3.3864e-03, 1.7198e-03, -3.1794e-04, 2.1261e-05, 0.0, 0.0),
    4: (28.032, -7.8188e-03, -3.7638e-03, 3.3709e-03, -8.4193e-04, 9.0496e-05, -3.3161e-06, 0.0),
    5: (-31.906, -1.9761e-02, 3.5416e-03, 4.7579e-04, -2.2854e-04, 2.233e-05, 0.0, 0.0),
    6: (-17.773, 8.9512e-02, -5.7438e-02, 2.7337e-02, -8.781e-03, 1.5891e-03, -1.2298e-04, 0.0),
    7: (0.0, 1.3439e-01, -7.0125e-02, 2.8873e-02, -5.8497e-03, -1.1792e-04, 0.0, 0.0),
    8: (0.0, -2.5147e-02, 8.073e-03, -3.6854e-03, 2.0457e-03, -8.3746e-04, 0.0, 0.0),
    9: (0.0, -6.9305e-02, 8.5558e-02, -5.5479e-02, 1.3742e-02, -4.8456e-04, 0.0, 0.0),
    11: (0.0, -3.6439e-02, 7.8446e-02, -5.4832e-02, 1.2889e-02, 0.0, 0.0, 0.0),
    12: (0.0, 2.4012e-02, -4.6833e-03, 7.3599e-04, -2.1978e-03, 1.5367e-03, -3.238e-04, 0.0),
    13: (11.946, 1.9405e-02, -4.8018e-03, -3.2703e-04, 5.3012e-04, -8.8501e-05, 0.0, 0.0),
    14: (0.0, -1.6812e-03, 1.402e-03, -4.2961e-04, 5.3686e-05, -5.5102e-06, 0.0, 0.0),
    15: (0.0, -1.3325e-02, 3.318e-03, -4.7268e-04, 2.5079e-05, 0.0, 0.0, 0.0),
    16: (-2.2918, -5.2284e-03, -4.9009e-04, 7.0878e-04, -3.0003e-04, 7.9436e-05, -1.0909e-05, 6.1686e-07),
    17: (-0.68251, 2.628e-01, -1.6909e-01, 8.7891e-02, -3.147e-02, 7.2828e-03, -9.6252e-04, 5.5283e-05),
    18: (-1.0435, 2.0853e-01, -1.2521e-01, 5.3682e-02, -1.6218e-02, 3.1851e-03, -3.6064e-04, 1.773e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11644651B2/embodiment-5")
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
