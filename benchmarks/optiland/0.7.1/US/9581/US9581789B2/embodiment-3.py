"""US9581789B2/embodiment-3: miniature camera lens, 5 elements, 5.62 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.62 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.49, 1.236, (1.544, 55.9)),  # 1
    (-5.35, -0.024, None),
    (INF, 0.149, None),  # 3: stop
    (-4.136, 0.316, (1.65, 21.5)),
    (4.156, 0.256, None),  # 5
    (-14.932, 0.47, (1.65, 21.5)),
    (-4.859, 0.069, None),
    (-3.367, 0.407, (1.544, 55.9)),
    (10.259, 0.54, None),
    (-10.836, 0.836, (1.544, 55.9)),  # 10
    (-32.677, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.676, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.9952, 2.497e-01, -2.3667e-01, 2.5107e-01, -1.9439e-01, 9.4591e-02, -2.0785e-02),
    2: (-76.59, -7.5195e-02, 1.3821e-01, -5.6098e-02, -4.7451e-02, 2.4864e-02, 3.3262e-04),
    4: (-39.205, -3.065e-02, 1.6642e-01, 6.3159e-01, -2.5639e+00, 3.332e+00, -1.5899e+00),
    5: (3.2776, 1.3626e-01, 9.1059e-02, 1.5167e+00, -5.0579e+00, 7.9639e+00, -5.0041e+00),
    6: (90.0, -8.9615e-02, 3.2912e-01, -4.2788e-01, 8.746e-01, -6.8134e-01, 0.0),
    7: (14.559, -3.7583e-01, 1.5121e+00, -3.6045e+00, 4.7716e+00, -2.4485e+00, 0.0),
    8: (0.52225, -1.6299e-01, 1.1775e+00, -2.6956e+00, 1.8034e+00, 1.6532e+00, -1.9676e+00),
    9: (85.204, 2.3483e-01, 1.6431e-01, -9.4764e-01, 1.1987e+00, -6.7235e-01, 1.3754e-01),
    10: (9.9992, -5.9579e-03, 6.787e-02, -4.9557e-02, 9.9877e-03, 3.1498e-04, -2.6707e-05),
    11: (-82.733, -5.9319e-02, 2.3825e-03, 1.3335e-02, -9.0049e-03, 1.9292e-03, -1.6427e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-3")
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
