"""US11372215B2/embodiment-2: miniature camera lens, 7 elements, 6.277 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.277 / 1.88
HALF_FIELD = 41.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.73, None),  # 1: stop
    (2.15948, 0.937, (1.4959, 81.66)),
    (7.28118, 0.174, None),
    (12.65604, 0.3, (1.67, 19.39)),
    (8.0024, 0.464, None),  # 5
    (-242.79893, 0.3, (1.67, 19.39)),
    (-94.0863, 0.03, None),
    (-51.69197, 0.419, (1.5444, 55.82)),
    (-47.54548, 0.577, None),
    (35.94747, 0.42, (1.67, 19.39)),  # 10
    (31.4741, 0.421, None),
    (5.89813, 0.827, (1.5444, 55.82)),
    (16.70332, 0.681, None),
    (26.95544, 0.672, (1.5346, 55.7)),
    (2.84366, 0.55, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.219, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.060009, -1.3768e-02, 4.856e-02, -9.7084e-02, 1.187e-01, -9.1711e-02, 4.5028e-02, -1.3617e-02, 2.3135e-03, -1.6914e-04),
    3: (0.0, -6.8358e-03, 2.7642e-02, -6.437e-02, 9.3401e-02, -8.406e-02, 4.7401e-02, -1.6346e-02, 3.1725e-03, -2.6739e-04),
    4: (0.0, 5.324e-03, -2.0324e-02, 5.5214e-02, -7.3529e-02, 6.0581e-02, -3.0932e-02, 9.4558e-03, -1.5261e-03, 9.3794e-05),
    5: (0.0, 8.5735e-03, -2.3259e-02, 8.8014e-02, -1.6653e-01, 1.9687e-01, -1.4696e-01, 6.7675e-02, -1.7561e-02, 1.9856e-03),
    6: (0.0, 5.2902e-03, -1.2218e-01, 2.7433e-01, -4.2859e-01, 4.4061e-01, -2.9644e-01, 1.25e-01, -2.9752e-02, 3.051e-03),
    7: (0.0, 1.0307e-01, -3.2858e-01, 4.8246e-01, -4.5424e-01, 2.7382e-01, -1.0707e-01, 2.7256e-02, -4.2207e-03, 3.0812e-04),
    8: (0.0, 1.2574e-01, -3.4359e-01, 4.7966e-01, -4.1185e-01, 2.1887e-01, -7.1059e-02, 1.364e-02, -1.4221e-03, 6.3003e-05),
    9: (0.0, -1.2849e-03, -2.3679e-02, 2.5332e-02, -1.8017e-02, 1.0676e-02, -5.0684e-03, 1.6067e-03, -2.8198e-04, 2.0384e-05),
    10: (0.0, 9.5423e-03, -3.2102e-02, 2.499e-02, -1.6934e-02, 8.6335e-03, -3.3417e-03, 8.9208e-04, -1.4248e-04, 9.9868e-06),
    11: (0.0, 1.7102e-02, -4.1153e-02, 3.1149e-02, -1.5599e-02, 5.0454e-03, -1.0503e-03, 1.3524e-04, -9.702e-06, 2.9353e-07),
    12: (0.0, 1.6853e-02, -3.0092e-02, 1.2804e-02, -3.3489e-03, 5.5488e-04, -5.7557e-05, 3.6351e-06, -1.284e-07, 1.9512e-09),
    13: (0.0, 3.7335e-02, -2.6865e-02, 7.9496e-03, -1.5141e-03, 1.8527e-04, -1.4348e-05, 6.918e-07, -1.9363e-08, 2.4422e-10),
    14: (0.0, -3.4163e-02, 3.5229e-03, -7.1839e-04, 1.7711e-04, -2.3704e-05, 1.8056e-06, -8.0628e-08, 1.9827e-09, -2.0841e-11),
    15: (-1.0, -5.5008e-02, 1.2063e-02, -2.4356e-03, 3.5365e-04, -3.3562e-05, 2.0265e-06, -7.5432e-08, 1.586e-09, -1.4455e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11372215B2/embodiment-2")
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
