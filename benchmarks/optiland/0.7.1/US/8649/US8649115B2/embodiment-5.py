"""US8649115B2/embodiment-5: miniature camera lens, 5 elements, 2.97 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.97 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.672, 0.365, (1.523, 51.5)),  # 1
    (-2.225, -0.09, None),
    (INF, 0.289, None),  # 3: stop
    (-3.357, 0.291, (1.65, 21.4)),
    (-4.228, 0.439, None),  # 5
    (-1.323, 0.24, (1.65, 21.4)),
    (-2.98, 0.05, None),
    (-2.78, 0.733, (1.53, 55.8)),
    (-0.788, 0.05, None),
    (1.47, 0.465, (1.53, 55.8)),  # 10
    (0.679, 0.85, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.509, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.2144, -1.5887e-01, -2.0888e-01, 9.1934e-02, -6.7001e-01, 3.5259e-02, -7.8807e-02),
    2: (-14.068, -2.4934e-01, -9.5908e-02, -1.4951e-01, 2.2085e-01, -2.9449e-01, 1.4814e-01),
    4: (-50.0, 6.0626e-03, -2.3276e-01, 4.0814e-01, -1.0164e+00, 1.2848e+00, -3.2624e-01),
    5: (-43.988, 3.106e-02, -3.6882e-01, 3.4261e-01, -4.5607e-01, 2.1951e-01, 1.7411e-01),
    6: (-2.6397, -1.7078e-01, -9.7194e-02, -3.4457e-02, 5.0041e-01, -2.5229e-01, 0.0),
    7: (-1.0, 6.7403e-03, -8.2238e-02, 1.5113e-01, -3.5488e-02, -6.3227e-03, 0.0),
    8: (3.6416, 1.0832e-01, 1.1441e-01, -2.4471e-01, 2.6695e-01, -1.3626e-01, 2.8667e-02),
    9: (-3.3502, -2.1432e-01, 2.462e-01, -1.514e-01, 6.4677e-02, 7.3531e-04, -5.4792e-03),
    10: (-4.8133, -5.0164e-02, 1.0477e-02, -3.9182e-04, -1.0055e-05, -2.7319e-05, 3.6627e-06),
    11: (-3.711, -6.1378e-02, 2.4212e-02, -8.0109e-03, 1.7591e-03, -2.1551e-04, 1.0838e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649115B2/embodiment-5")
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
