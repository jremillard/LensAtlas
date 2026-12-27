"""US11567299B2/embodiment-3: miniature camera lens, 7 elements, 6.158 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.158 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.468, None),  # 1: stop
    (5.4014152, 0.493, (2.001, 8.44)),
    (14.13623705, 0.05, None),
    (11.65854746, 0.2, (1.661, 20.4)),
    (5.499580028, 0.794, None),  # 5
    (-84.78586346, 0.833, (1.565, 58)),
    (-9.446244016, 0.05, None),
    (10.1705759, 0.293, (1.661, 20.4)),
    (8.299728444, 0.335, None),
    (-23.89336668, 1.397, (1.565, 54.5)),  # 10
    (-18.86523306, 0.998, None),
    (-8.597997285, 1.567, (1.565, 58)),
    (-2.306859354, 0.05, None),
    (4.262214926, 1.343, (1.661, 20.4)),
    (1.816246036, 1.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-2.799209, -4.884782e-04, -4.82584e-04, 1.359708e-04, -1.551034e-05),
    5: (1.294944, -1.533054e-03, -6.351386e-04, 1.236536e-04, -1.888967e-05),
    6: (32.76487, -1.747309e-03, -1.033894e-03, 1.303549e-04, -3.838865e-05),
    7: (-3.144359, -9.580182e-03, -1.078936e-04, -1.977229e-05, -1.232249e-05),
    8: (12.69966, -1.523385e-02, -4.207936e-04, -1.265021e-04, 5.999883e-06),
    9: (-4.759874, -7.183073e-03, -4.915479e-04, 3.522344e-05, 3.043159e-06),
    10: (50.0, -5.634744e-03, 2.803615e-04, 5.018122e-05, -2.265976e-06),
    11: (25.36329, -3.499732e-03, 4.190059e-05, -3.938402e-05, 2.050014e-06),
    12: (-2.381337, 2.234887e-03, -6.143953e-05, -1.630222e-05, 5.750782e-07),
    13: (-2.568091, -8.913811e-04, -2.202309e-05, 1.301054e-05, -4.448378e-07),
    14: (-15.70552, -9.767228e-04, -3.11381e-04, 1.832144e-05, -3.421652e-07),
    15: (-4.442539, -2.465185e-03, 6.284646e-05, -1.043603e-06, 2.025937e-09),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11567299B2/embodiment-3")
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
