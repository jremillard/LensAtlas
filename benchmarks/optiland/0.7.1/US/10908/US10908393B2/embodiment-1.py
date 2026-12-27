"""US10908393B2/embodiment-1: wide-angle lens, 7 elements, 2.88 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.88 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.125, 0.2, (1.545, 56.1)),  # 1
    (4.186, 0.585, None),
    (2.478, 0.2, (1.671, 19.5)),
    (2.348, 0.456, None),
    (INF, -0.241, None),  # 5: stop
    (1.671, 0.608, (1.544, 56)),
    (-2.904, 0.284, None),
    (43.552, 0.2, (1.671, 19.5)),
    (3.054, 0.124, None),
    (2.548, 0.307, (1.544, 56)),  # 10
    (2.644, 0.428, None),
    (-199.229, 0.534, (1.544, 56)),
    (-1.118, 0.392, None),
    (8.121, 0.25, (1.559, 40.4)),
    (0.986, 0.6, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.365, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-86.541, 1.405e-01, -1.6737e-01, 2.0525e-01, -2.3375e-01, 1.9856e-01, -1.1236e-01, 3.9377e-02, -7.6753e-03, 6.3353e-04),
    2: (8.9386, 2.2708e-01, -5.3948e-01, 1.6714e+00, -3.7682e+00, 5.4653e+00, -5.0334e+00, 2.8396e+00, -8.9659e-01, 1.2179e-01),
    3: (-19.351, -2.0179e-02, -3.3968e-02, -6.3888e-01, 2.4664e+00, -5.3258e+00, 6.8135e+00, -5.1024e+00, 2.0911e+00, -3.6377e-01),
    4: (-18.309, -6.1755e-02, -1.2781e-02, -5.5922e-01, 2.4002e+00, -5.7667e+00, 8.3042e+00, -6.9914e+00, 3.185e+00, -6.0613e-01),
    6: (-4.4945, 5.237e-02, -1.3358e-02, 3.5625e-02, -4.5672e-02, 1.3349e-02, 1.2507e-02, -2.9559e-03, -1.3768e-02, 1.4201e-02),
    7: (-2.8016, 1.6862e-02, -6.5351e-02, 8.9064e-02, -4.2507e-02, -2.5782e-02, 4.3755e-03, 1.2059e-02, 1.3077e-02, -4.0304e-03),
    8: (-89.71, 1.4204e-01, -3.9906e-01, 4.6349e-01, -2.8255e-01, 1.1446e-02, 4.0538e-02, 2.3417e-03, 1.0907e-03, -1.8842e-03),
    9: (4.6734, 6.2868e-02, -3.8282e-02, -3.4218e-01, 6.3686e-01, 9.323e-02, -1.5784e+00, 2.08e+00, -1.1742e+00, 2.541e-01),
    10: (-36.848, -1.4154e-02, -1.0253e-01, 5.1143e-01, -1.2422e+00, 1.9314e+00, -1.9821e+00, 1.3211e+00, -5.0484e-01, 8.14e-02),
    11: (-71.162, 9.6525e-02, -5.9375e-01, 1.0937e+00, -7.154e-01, -1.1032e+00, 2.8685e+00, -2.7097e+00, 1.2409e+00, -2.2641e-01),
    12: (58.68, 3.9209e-02, -3.8394e-01, 1.6791e+00, -3.9969e+00, 5.7812e+00, -5.2612e+00, 2.9426e+00, -9.2967e-01, 1.2701e-01),
    13: (-2.3757, 1.5626e-01, -2.3588e-01, 4.2674e-01, -4.9809e-01, 4.3329e-01, -2.7259e-01, 1.0471e-01, -2.0959e-02, 1.6405e-03),
    14: (3.4522, -1.8156e-01, 1.538e-01, -9.031e-02, 4.0455e-02, -1.2723e-02, 2.6056e-03, -3.2635e-04, 2.2587e-05, -6.6046e-07),
    15: (-5.3544, -1.2795e-01, 9.003e-02, -4.5026e-02, 1.5034e-02, -3.2773e-03, 4.5271e-04, -3.7193e-05, 1.5895e-06, -2.5019e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908393B2/embodiment-1")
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
