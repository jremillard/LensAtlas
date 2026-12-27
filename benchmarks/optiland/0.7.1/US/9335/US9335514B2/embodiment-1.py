"""US9335514B2/embodiment-1: miniature camera lens, 5 elements, 1.29 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.29 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.543, 0.456, (1.65, 21.5)),  # 1
    (64.803, 0.284, None),
    (INF, 0.023, None),  # 3: stop
    (-49.467, 0.422, (1.544, 55.9)),
    (-1.26, 0.03, None),  # 5
    (-3.462, 0.23, (1.65, 21.5)),
    (3.823, 0.046, None),
    (-2.781, 0.558, (1.544, 55.9)),
    (-0.436, 0.03, None),
    (0.847, 0.28, (1.535, 55.7)),  # 10
    (0.355, 0.375, None),
    (INF, 0.24, (1.517, 64.2)),
    (INF, 0.218, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-58.653, 2.8101e-01, -8.0525e-02, -1.185e-01, 6.2503e-01, -7.5196e-01, 3.7407e-01, -1.518e-02),
    2: (-85.0, 5.5982e-01, 2.0965e+00, -3.1239e+01, 1.9255e+02, -6.1294e+02, 1.0001e+03, -6.6089e+02),
    4: (7.7712, -2.4187e-01, 6.8993e+00, -3.3457e+01, -3.577e+03, 7.0894e+04, -5.1847e+05, 1.3086e+06),
    5: (-0.37856, -3.1985e+00, 1.2334e+01, -6.501e+01, 7.2133e+02, -6.8e+03, 2.8677e+04, -4.4482e+04),
    6: (45.014, -4.2265e+00, 1.183e+01, -3.2274e+01, 2.1256e+02, -2.3111e+03, 1.1089e+04, -1.6148e+04),
    7: (-90.0, -4.475e-01, -2.9275e+00, 5.5575e+00, -1.1157e+00, 9.8157e-02, 8.7363e-02, -2.0845e+00),
    8: (12.713, 1.6254e+00, -8.1112e+00, 1.0036e+01, 5.0063e+01, -1.8604e+02, 2.4814e+02, -1.2798e+02),
    9: (-4.0772, -2.3487e+00, 1.1681e+01, -4.2536e+01, 9.509e+01, -9.813e+01, 3.5965e+01, -1.1102e+00),
    10: (-8.1252, -5.6578e-01, 7.0502e-01, -2.3178e+00, 6.311e+00, -9.0817e+00, 6.7125e+00, -1.9986e+00),
    11: (-3.6318, -6.2529e-01, 1.1961e+00, -2.3185e+00, 3.29e+00, -2.8967e+00, 1.3805e+00, -2.7084e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335514B2/embodiment-1")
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
