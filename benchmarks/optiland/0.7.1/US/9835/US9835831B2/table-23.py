"""US9835831B2/table-23: miniature camera lens, 7 elements, 7.963 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 7.963 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.25741102, 4.194, (1.65, 21.4)),  # 1
    (249.1225869, 0.756, None),
    (35.33386893, 1.38, (1.565, 58)),
    (5.237191673, 5.183, None),
    (9.353367306, 1.633, (1.55, 56.5)),  # 5
    (-731.5920373, 0.05, None),
    (INF, 1.265, None),  # 7: stop
    (-4.269794289, 1.539, (1.65, 21.4)),
    (-7.022091895, 0.05, None),
    (26.01930755, 5.494, (1.565, 58)),  # 10
    (-10.74451776, 0.05, None),
    (13.31994285, 6.926, (1.565, 58)),
    (-16.27410602, 3.385, None),
    (-8.075088802, 0.87, (1.65, 21.4)),
    (-16.06479743, 0.3, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 1.725, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.2740509, 6.063994e-05, 3.106379e-07, 7.03707e-09, 1.847e-11, -6.9e-13, 0.0),
    2: (49.0, 2.538166e-04, 1.510051e-06, 3.273984e-08, 4.391e-10, -9.58e-12, 7e-14),
    4: (6.032207, -5.64585e-05, 8.820465e-06, 2.27492e-08, -1.9174e-09, 6.62e-12, 4e-14),
    5: (-1.9630902, 5.076614e-04, 9.249612e-07, 8.824704e-07, 2.278497e-08, -1.10084e-09, 5.46e-12),
    6: (-0.0460009, -2.373762e-04, -1.167773e-05, 2.041107e-06, -1.142338e-08, -9.73638e-09, 4.5166e-10),
    7: (-51.0, -5.368718e-04, 8.509966e-06, 4.016836e-07, 4.836128e-08, -7.58346e-09, 4.2202e-10),
    8: (-1.2096807, 4.498802e-03, -1.075804e-05, -7.841815e-07, 2.845209e-08, 5.70849e-09, -3.092e-11),
    9: (-4.552125, 1.783222e-03, 1.129836e-05, -5.336123e-07, -4.8514e-10, -2.19e-11, -2.75e-12),
    10: (-48.37869, -3.51253e-04, 9.947697e-06, -2.123288e-07, -2.45431e-09, 2.9766e-10, -4.76e-12),
    11: (-0.5071997, -3.205531e-04, 4.753289e-06, -6.764542e-08, -1.7154e-09, 2.994e-11, -6e-14),
    12: (-0.5628262, 8.511538e-05, -1.481707e-06, 7.64132e-09, -1.6241e-10, -1.92e-12, 5e-14),
    13: (-20.87535, 4.739271e-05, -1.077151e-06, -3.657354e-08, -1.2232e-10, 1.138e-11, -3e-14),
    14: (-1.08551448, 1.851742e-04, 2.069437e-06, 3.531386e-08, 3.9041e-10, -2.621e-11, 3.6e-13),
    15: (-3.740577, 5.330067e-04, 6.847817e-06, -1.15663e-09, -1.58224e-09, -2.478e-11, 5.6e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835831B2/table-23")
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
