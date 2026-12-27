"""US11971523B2/example-4: miniature camera lens, 8 elements, 4.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.36 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3142, None),  # 1: stop
    (2.2194, 0.4558, (1.54, 55.9)),
    (6.793, 0.3069, None),
    (11.6175, 0.2, (1.7, 30.3)),
    (2.3853, 0.0673, None),  # 5
    (3.1497, 0.6851, (1.62, 60.3)),
    (-2.4537, 0.1126, None),
    (-21.288, 0.2, (1.61, 61.2)),
    (6.3878, 0.3427, None),
    (100.0, 0.188, (1.7, 30.3)),  # 10
    (-26.231, 0.15, None),
    (11.0952, 0.4259, (1.75, 44.9)),
    (9.5018, 0.5879, None),
    (12.5281, 0.4716, (1.54, 55.9)),
    (9.9474, 0.1894, None),  # 15
    (-3.8911, 0.7645, (1.72, 29.6)),
    (7.0803, 0.1324, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.134, -4.73e-03, 2.2361e-02, -9.521e-02, 2.2249e-01, -3.1815e-01, 2.8612e-01, -1.5793e-01, 4.955e-02, -6.9e-03),
    3: (6.5309, 1.597e-03, -5.048e-02, 1.9385e-01, -5.1966e-01, 8.6051e-01, -8.788e-01, 5.3768e-01, -1.7941e-01, 2.4536e-02),
    4: (56.9029, -1.374e-01, 8.1845e-02, -2.4888e-01, 5.558e-01, -8.1434e-01, 7.8067e-01, -4.741e-01, 1.6521e-01, -2.531e-02),
    5: (-0.2112, -1.2689e-01, 1.1208e-01, -2.2081e-01, 2.9061e-01, -2.7099e-01, 1.8195e-01, -8.117e-02, 2.0562e-02, -2.14e-03),
    6: (0.6306, -2.724e-02, 5.8265e-02, -1.3044e-01, 1.6794e-01, -1.8659e-01, 1.6703e-01, -9.691e-02, 3.1562e-02, -4.48e-03),
    7: (-0.2113, 1.0964e-02, 2.492e-02, -8.422e-02, 1.375e-01, -1.4049e-01, 9.4219e-02, -3.906e-02, 9.75e-03, -1.3e-03),
    8: (39.2416, 2.7435e-02, 1.259e-01, -3.704e-01, 6.2299e-01, -7.4198e-01, 6.1054e-01, -3.1446e-01, 8.9934e-02, -1.092e-02),
    9: (-4.7029, -3.818e-02, 1.3967e-01, -3.0864e-01, 4.9374e-01, -5.9894e-01, 4.9874e-01, -2.6046e-01, 7.7673e-02, -1.033e-02),
    10: (-80.0, -7.993e-02, 1.7226e-02, -5.83e-03, -3.883e-02, 1.8888e-01, -3.1311e-01, 2.3983e-01, -8.699e-02, 1.2039e-02),
    11: (-80.0, -6.51e-03, -7.792e-02, 7.7234e-02, -8.405e-02, 1.959e-01, -2.7706e-01, 1.9821e-01, -6.965e-02, 9.665e-03),
    12: (21.023, 2.2701e-02, -7.605e-02, 1.6134e-02, 4.3773e-02, -6.267e-02, 4.5418e-02, -2.161e-02, 6.449e-03, -8.8e-04),
    13: (33.011, -3.092e-02, -1.454e-02, -2.59e-03, 3.747e-03, -2.55e-03, 2.31e-03, -1.75e-03, 6.49e-04, -8.9e-05),
    14: (40.8227, -1.1346e-01, -4.777e-02, 1.3424e-02, 4.0264e-02, -6.707e-02, 5.0497e-02, -2.057e-02, 4.295e-03, -3.5e-04),
    15: (-76.2006, -1.507e-02, -7.731e-02, 7.0605e-02, -2.909e-02, 2.34e-03, 2.75e-03, -1.16e-03, 1.87e-04, -1.1e-05),
    16: (0.3906, 1.419e-02, -3.8e-04, -3.9e-04, 3.587e-03, -5.33e-03, 2.872e-03, -7.5e-04, 9.44e-05, -4.4e-06),
    17: (-6.3003, -3.51e-02, 1.8336e-02, -7.08e-03, 1.66e-03, -2.3e-04, 1.51e-05, 3.29e-09, -5.7e-08, 2.34e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971523B2/example-4")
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
