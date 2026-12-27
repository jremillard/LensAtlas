"""US12105263B2/table-9: wide-angle lens, 7 elements, 2.67 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.67 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.032, None),  # 1: stop
    (5.086, 0.296, (1.545, 55.912)),
    (-14.33, 0.03, None),
    (2.994, 0.23, (1.661, 20.412)),
    (1.931, 0.1, None),  # 5
    (7.852, 0.468, (1.545, 55.912)),
    (12.222, 0.1, None),
    (6.931, 0.414, (1.545, 55.912)),
    (-12.487, 0.1, None),
    (1.02, 0.2, (1.661, 20.412)),  # 10
    (0.9, 0.38, None),
    (1.601, 0.413, (1.545, 55.912)),
    (-15.453, 0.63, None),
    (8.796, 0.3, (1.545, 55.912)),
    (2.012, 0.295, None),  # 15
    (INF, 0.11, (1.517, 64.167)),
    (INF, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.0945, -9.2598e-02, 2.6641e+00, -3.7214e+01, 2.9643e+02, -1.4327e+03, 4.2734e+03, -7.6766e+03, 7.5989e+03, -3.1758e+03),
    3: (-99.0, -5.2988e-02, -6.4653e-01, 1.0261e+01, -6.9022e+01, 2.6607e+02, -6.0543e+02, 7.7207e+02, -4.7999e+02, 9.8254e+01),
    4: (-65.03, 2.0647e-02, -8.1321e-01, 3.1364e+00, -5.4037e+00, -1.049e+01, 7.8205e+01, -1.8027e+02, 1.9454e+02, -8.1386e+01),
    5: (-10.172, 6.3748e-02, -6.7535e-01, 2.3625e+00, -5.4162e+00, 7.2837e+00, -4.7075e+00, -6.9818e-01, 2.8253e+00, -1.1623e+00),
    6: (52.409, 1.1895e-01, 2.0566e-01, -3.051e+00, 1.2807e+01, -3.0542e+01, 4.4547e+01, -3.9479e+01, 1.95e+01, -4.1098e+00),
    7: (92.482, -4.18e-01, 2.9229e+00, -1.1561e+01, 2.9014e+01, -4.8207e+01, 5.2439e+01, -3.5821e+01, 1.3872e+01, -2.3092e+00),
    8: (17.788, -4.2943e-01, 2.2386e+00, -7.2681e+00, 1.557e+01, -2.2711e+01, 2.2228e+01, -1.3948e+01, 5.0474e+00, -7.9532e-01),
    9: (37.994, -4.2382e-02, -4.3149e-01, 1.7334e+00, -4.0657e+00, 6.0248e+00, -5.5941e+00, 3.1307e+00, -9.5238e-01, 1.1959e-01),
    10: (-7.8951, 2.9338e-01, -5.3755e-01, 6.0661e-01, -4.7889e-01, 2.6053e-01, -1.0071e-01, 2.6933e-02, -4.3615e-03, 3.1108e-04),
    11: (-8.3497, 2.654e-01, -4.5085e-01, 4.3977e-01, -2.8181e-01, 1.0907e-01, -2.3727e-02, 2.5033e-03, -5.9547e-05, -5.9636e-06),
    12: (-17.179, 8.5272e-02, -1.101e-01, 1.3929e-01, -1.391e-01, 8.2796e-02, -2.9249e-02, 6.0771e-03, -6.8799e-04, 3.2785e-05),
    13: (-43.691, -7.4066e-02, 2.1057e-01, -1.9091e-01, 9.4985e-02, -2.8702e-02, 5.1595e-03, -4.9625e-04, 1.8003e-05, 2.1751e-07),
    14: (5.558, -3.6638e-01, 2.6721e-01, -1.2569e-01, 3.9457e-02, -7.8171e-03, 9.3206e-04, -6.1541e-05, 1.7986e-06, -6.3965e-09),
    15: (-2.0625, -2.2608e-01, 1.388e-01, -5.0795e-02, 1.1347e-02, -1.5184e-03, 1.1012e-04, -2.6117e-06, -1.4036e-07, 7.416e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12105263B2/table-9")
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
