"""US11385442B2/embodiment-7: wide-angle lens, 7 elements, 2.53 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.53 / 1.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.828, 0.32, (1.544, 55.9)),  # 1
    (-2.287, 0.056, None),
    (2.606, 0.313, (1.544, 55.9)),
    (2.382484, 0.126, None),
    (INF, 0.05, None),  # 5: stop
    (1.865, 0.594, (1.544, 55.9)),
    (-4.278, 0.109, None),
    (5.576, 0.265, (1.671, 19.5)),
    (2.43, 0.31, None),
    (2.519, 0.18, (1.66, 20.3)),  # 10
    (1.637, 0.163, None),
    (-4.817, 0.735, (1.544, 55.9)),
    (-0.841, 0.05, None),
    (2.109, 0.52, (1.544, 55.9)),
    (0.829, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-17.76, -1.2084e-01, 2.7848e-01, -3.9766e-01, 3.4076e-01, -1.6404e-01, 4.0672e-02, -3.9831e-03),
    2: (-24.218, 2.9437e-02, 4.0626e-02, -1.125e-01, 1.1291e-01, -2.4099e-02, 0.0, 0.0),
    3: (-1.1063, -1.0542e-01, 1.3159e-01, -2.0786e-01, 2.2394e-01, -3.7716e-02, 0.0, 0.0),
    4: (-13.401, -2.9504e-01, 4.257e-01, -5.6507e-01, 4.8435e-01, -1.2602e-01, 0.0, 0.0),
    6: (-7.4247, -2.3384e-02, -2.065e-02, -5.5001e-02, 6.4762e-02, -5.7973e-02, 0.0, 0.0),
    7: (-4.7653, 8.5924e-02, -4.4478e-01, 5.6255e-01, -3.2185e-01, 3.4091e-02, 0.0, 0.0),
    8: (-1.0, 6.0906e-02, -4.9693e-01, 4.3747e-01, 1.3137e-01, -3.2e-01, 1.061e-01, 0.0),
    9: (1.9191, 1.9585e-03, -2.4576e-01, 2.3285e-01, -6.6955e-02, -5.6934e-03, 0.0, 0.0),
    10: (-89.998, -2.5253e-01, 3.4039e-01, -5.036e-01, 4.8923e-01, -2.1305e-01, 3.148e-02, 0.0),
    11: (-32.699, -2.139e-01, 3.2372e-01, -4.35e-01, 2.5812e-01, 1.4317e-02, -6.6898e-02, 1.7712e-02),
    12: (7.5403, -4.028e-02, 4.6475e-01, -1.0211e+00, 1.1673e+00, -7.1032e-01, 2.2204e-01, -2.8435e-02),
    13: (-5.6043, -3.6273e-01, 7.0668e-01, -1.0538e+00, 9.5326e-01, -4.48e-01, 1.0309e-01, -9.2712e-03),
    14: (-0.11205, -1.6293e-02, -2.8866e-01, 2.6766e-01, -1.2523e-01, 3.261e-02, -4.4322e-03, 2.435e-04),
    15: (-4.1114, -3.5851e-02, -3.9983e-02, 3.4473e-02, -1.2963e-02, 2.618e-03, -2.7755e-04, 1.2097e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11385442B2/embodiment-7")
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
