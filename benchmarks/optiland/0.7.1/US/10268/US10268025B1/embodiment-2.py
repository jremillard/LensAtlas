"""US10268025B1/embodiment-2: miniature camera lens, 7 elements, 3.791 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.791 / 2.2
HALF_FIELD = 38.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.07, None),  # 1: stop
    (42.2138, 0.211, (1.6713, 19.24)),
    (15.8359, 0.057, None),
    (2.9604, 0.845, (1.8042, 46.5)),
    (-8.8151, 0.03, None),  # 5
    (13.6564, 0.21, (1.6713, 19.24)),
    (4.7142, 0.606, None),
    (8.9485, 0.326, (1.6713, 19.24)),
    (3.751, 0.14, None),
    (-5.8974, 0.589, (1.8042, 46.5)),  # 10
    (-1.6954, 0.03, None),
    (-4.9514, 0.574, (1.5352, 56.09)),
    (24.537, 0.03, None),
    (8.5028, 0.744, (1.5352, 56.09)),
    (2.0044, 0.33, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-93.081, -9.8345e-02, 1.7134e-02, 6.5111e-02, -1.6636e-01, 2.909e-01, -2.7233e-01, 9.5851e-02),
    3: (-100.81, -1.5193e-01, 1.6494e-01, -2.4242e-01, 4.7691e-01, -5.9959e-01, 3.7563e-01, -9.7693e-02),
    4: (-19.495, 4.7121e-02, -8.4739e-03, -1.2868e-02, 3.5116e-02, -2.9554e-02, -1.5585e-02, 9.9123e-03),
    5: (-51.987, -3.2899e-02, -2.0165e-01, 4.8905e-01, -4.3409e-01, 1.7741e-01, -1.2155e-01, 6.5336e-02),
    6: (0.0, -7.4668e-02, -2.5766e-01, 6.2293e-01, -4.494e-01, 1.7688e-01, -2.5786e-01, 1.5971e-01),
    7: (0.0, -6.0074e-02, -5.8986e-02, 1.0707e-01, -4.8094e-02, 3.7699e-02, -1.0708e-01, 6.0987e-02),
    8: (59.504, -1.3676e-01, -1.8244e-02, -3.3605e-02, 2.726e-02, 2.1758e-02, -3.8337e-02, 9.3832e-03),
    9: (5.5996, -1.2896e-01, 8.6727e-03, 1.4955e-03, -1.5771e-04, 1.8682e-03, -9.374e-04, 7.2567e-05),
    10: (1.8177, 1.0809e-02, 2.319e-02, -8.6815e-03, -2.2652e-04, 8.1606e-04, -2.2035e-05, -9.0705e-05),
    11: (-4.937, -4.9241e-02, 3.167e-02, -8.1703e-04, -4.5067e-04, -9.43e-05, -1.7579e-05, 8.476e-06),
    12: (-28.084, -5.753e-02, 2.5907e-03, 8.3591e-04, 1.0602e-04, 1.8485e-04, 4.2488e-05, 3.1991e-06),
    13: (80.512, 2.5559e-04, -1.4279e-04, -6.2416e-05, -1.7285e-06, 6.115e-07, 4.6335e-08, 2.0215e-08),
    14: (-99.114, 1.0617e-05, -4.9678e-04, 4.2174e-05, 9.3727e-06, 1.0465e-07, -1.1283e-07, 2.9073e-09),
    15: (-10.953, -2.1687e-02, 2.6139e-03, -2.5919e-04, -3.4403e-06, 8.6622e-07, 1.9401e-07, -1.9016e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10268025B1/embodiment-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
