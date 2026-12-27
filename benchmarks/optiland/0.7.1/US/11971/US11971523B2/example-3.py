"""US11971523B2/example-3: miniature camera lens, 8 elements, 4.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2962, None),  # 1: stop
    (2.243, 0.4378, (1.54, 55.9)),
    (6.324, 0.3348, None),
    (9.7053, 0.2, (1.7, 30.3)),
    (2.3292, 0.0679, None),  # 5
    (3.1183, 0.728, (1.62, 60.3)),
    (-2.1714, 0.1542, None),
    (-5.9252, 0.2, (1.61, 61.2)),
    (5.8152, 0.2397, None),
    (9.8914, 0.188, (1.7, 30.3)),  # 10
    (11.4196, 0.15, None),
    (4.6752, 0.3688, (1.75, 44.9)),
    (9.6297, 0.5978, None),
    (15.0615, 0.4075, (1.54, 55.9)),
    (11.6502, 0.3284, None),  # 15
    (-3.4992, 0.7745, (1.72, 29.6)),
    (7.2796, 0.1227, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.1715, -6.63e-03, 3.7376e-02, -1.6625e-01, 4.2843e-01, -6.8005e-01, 6.7893e-01, -4.1545e-01, 1.4333e-01, -2.156e-02),
    3: (2.9461, -2.24e-03, -5.737e-02, 2.5158e-01, -7.0279e-01, 1.1945e+00, -1.2427e+00, 7.6899e-01, -2.5733e-01, 3.489e-02),
    4: (26.8044, -1.5975e-01, 1.4355e-01, -4.8251e-01, 1.1354e+00, -1.7293e+00, 1.7014e+00, -1.0488e+00, 3.6901e-01, -5.693e-02),
    5: (-0.2712, -1.4867e-01, 2.0288e-01, -5.0498e-01, 8.5866e-01, -9.7483e-01, 7.254e-01, -3.3539e-01, 8.6315e-02, -9.34e-03),
    6: (0.4924, -3.74e-02, 1.0868e-01, -2.8366e-01, 4.3967e-01, -4.8149e-01, 3.6972e-01, -1.8533e-01, 5.4625e-02, -7.3e-03),
    7: (-0.2438, -2.37e-03, 6.884e-02, -1.5371e-01, 2.1006e-01, -1.9621e-01, 1.3274e-01, -6.408e-02, 2.0559e-02, -3.28e-03),
    8: (2.3479, 6.836e-03, 2.5158e-01, -6.7387e-01, 1.062e+00, -1.1319e+00, 8.216e-01, -3.8128e-01, 1.0072e-01, -1.15e-02),
    9: (-1.4082, -5.792e-02, 2.5121e-01, -6.0201e-01, 9.1628e-01, -9.4198e-01, 6.4539e-01, -2.7973e-01, 6.9738e-02, -7.76e-03),
    10: (-80.0, -8.206e-02, 1.4499e-01, -2.9749e-01, 3.1735e-01, -9.242e-02, -1.2949e-01, 1.3866e-01, -5.223e-02, 7.149e-03),
    11: (34.0075, -9.917e-02, 2.0025e-01, -4.0021e-01, 4.2298e-01, -1.6397e-01, -7.587e-02, 1.0348e-01, -3.972e-02, 5.473e-03),
    12: (1.4782, -8.722e-02, 1.3322e-01, -1.9976e-01, 1.6307e-01, -6.496e-02, 2.949e-03, 7.583e-03, -2.67e-03, 2.87e-04),
    13: (33.1631, -7.221e-02, 4.6012e-02, -2.094e-02, -3.283e-02, 5.3785e-02, -3.499e-02, 1.1883e-02, -2.02e-03, 1.28e-04),
    14: (67.3767, -1.0733e-01, -5.379e-02, 2.7506e-02, 3.8067e-02, -7.781e-02, 6.278e-02, -2.697e-02, 5.99e-03, -5.3e-04),
    15: (-80.0, -7.21e-03, -8.847e-02, 8.4931e-02, -4.379e-02, 1.0862e-02, -1.5e-04, -5.8e-04, 1.21e-04, -7.4e-06),
    16: (0.7419, 1.7401e-02, -4.36e-03, -6.75e-03, 1.5568e-02, -1.486e-02, 7.085e-03, -1.81e-03, 2.37e-04, -1.2e-05),
    17: (-9.1917, -2.817e-02, 7.361e-03, 2.14e-04, -1.05e-03, 3.81e-04, -7.1e-05, 7.5e-06, -4.3e-07, 1.04e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971523B2/example-3")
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
