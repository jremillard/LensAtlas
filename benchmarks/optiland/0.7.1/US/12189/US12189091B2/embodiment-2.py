"""US12189091B2/embodiment-2: miniature camera lens, 7 elements, 1.16 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.16 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.888, 1.818, (1.773, 49.6)),  # 1
    (3.75, 0.661, None),
    (2.458, 0.599, (1.544, 56)),
    (0.735, 0.846, None),
    (108.603, 1.25, (1.661, 20.4)),  # 5
    (-4.064, 0.069, None),
    (INF, -0.019, None),  # 7: stop
    (1.772, 0.575, (1.544, 56)),
    (-1.06, 0.044, None),
    (-35.644, 0.36, (1.661, 20.4)),  # 10
    (1.235, 0.235, None),
    (7.983, 1.107, (1.729, 54.7)),
    (-1.636, 0.035, None),
    (5.409, 0.48, (1.661, 20.4)),
    (1.749, 0.253, None),  # 15
    (INF, 0.61, (1.517, 64.2)),
    (INF, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-3.8345, -1.0446e-02, -4.8168e-04, -8.6884e-04, 4.2689e-04, -5.1852e-05, 1.6985e-06),
    4: (-0.75782, 2.74e-02, 6.3032e-02, -1.3087e-01, 2.3784e-01, -2.2797e-01, 1.7697e-02),
    5: (350.03, -7.6238e-02, 2.6687e-02, 1.9208e-01, 1.9208e-01, -9.1248e-02, 2.9971e-02),
    6: (29.433, -2.3055e-01, 1.1902e+00, -2.6349e+00, 4.079e+00, -1.0659e+00, 1.4524e+00),
    8: (-18.47, 6.9957e-02, 1.2927e-01, -7.6226e-01, 4.6282e-01, -2.6007e-01, 1.9331e+00),
    9: (-3.0565, -9.8075e-02, -5.8603e-01, 1.1496e+00, -1.1148e+00, -5.2729e-01, 8.6845e-01),
    10: (-99.904, -3.504e-01, 1.3787e-01, -2.3625e-01, 4.383e-01, 1.5883e-02, -4.492e-01),
    11: (-8.2396, 1.1503e-02, 3.5331e-02, 9.1308e-04, -3.4285e-03, -1.6462e-02, 4.5765e-03),
    14: (-84.961, -1.9959e-01, -2.6054e-02, 3.6438e-02, -1.324e-02, -1.1609e-04, -4.6953e-04),
    15: (-6.2486, -1.5029e-01, 3.9303e-02, -8.6875e-03, 2.526e-04, 4.796e-05, 2.5092e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12189091B2/embodiment-2")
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
