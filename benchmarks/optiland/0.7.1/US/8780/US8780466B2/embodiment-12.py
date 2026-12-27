"""US8780466B2/embodiment-12: miniature camera lens, 5 elements, 1.95 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.95 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.022, None),  # 1: stop
    (1.893, 0.305, (1.53, 55.8)),
    (-20.833, 0.038, None),
    (3.383, 0.237, (1.614, 25.6)),
    (2.869, 0.13, None),  # 5
    (-6.408, 0.445, (1.535, 56.3)),
    (-0.847, 0.087, None),
    (-0.448, 0.24, (1.632, 23.4)),
    (-0.799, 0.03, None),
    (0.474, 0.288, (1.53, 55.8)),  # 10
    (0.456, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.392, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6471, -5.085e-02, -3.289e-01, -3.1315e+00, 1.7056e+01, -1.5425e+01, -1.4416e+01, 0.0),
    3: (20.0, -7.9328e-01, 2.5218e-01, 2.6375e+00, -9.1995e+00, 1.407e+01, 6.9803e+01, 0.0),
    4: (-14.325, -9.7552e-01, -1.286e-01, 2.2706e+00, -4.2026e+00, 6.8758e+00, -9.9636e+00, 0.0),
    5: (14.671, -7.55e-01, -2.2353e-01, -3.036e-01, -3.0544e-01, -1.6828e+00, 4.5761e-01, 0.0),
    6: (16.243, -2.8928e-01, -3.0029e-01, 5.2963e-01, 9.6134e-01, 2.5288e+00, -3.8765e+00, -1.4026e+00),
    7: (-0.12233, -1.6609e-01, 3.9933e-01, -8.4259e-01, 1.2082e+00, 4.9176e+00, -9.1884e-01, 0.0),
    8: (-4.0044, -3.7924e-01, -4.4298e-01, 2.0173e+00, -6.1436e-01, 1.8775e+00, 2.4626e+00, -5.8025e+00),
    9: (-0.97067, 6.6011e-01, -7.812e-01, 3.9348e-01, 8.6335e-01, 2.8938e-01, -1.0821e-01, -4.43e-02),
    10: (-3.2906, -4.4843e-01, 9.2671e-02, -1.4444e-01, 7.3495e-03, 1.1135e-01, 1.6824e-01, -1.3794e-01),
    11: (-2.5082, -4.0693e-01, 2.0462e-01, -5.8224e-02, -8.2144e-03, -3.2535e-03, 5.0877e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780466B2/embodiment-12")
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
