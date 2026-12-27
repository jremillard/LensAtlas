"""US10996435B2/embodiment-7: miniature camera lens, 7 elements, 4.242 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.242 / 1.55
HALF_FIELD = 39.672

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.2701, 0.2883, (1.546, 56.11)),  # 1
    (3.1232, 0.0569, None),
    (3.3783, 0.6681, (1.546, 56.11)),
    (-25.4818, 0.02, None),
    (INF, 0.0232, None),  # 5: stop
    (3.3199, 0.2927, (1.666, 20.37)),
    (2.0544, 0.3394, None),
    (14.3772, 0.4469, (1.738, 42.02)),
    (-11.5079, 0.6185, None),
    (-5.4035, 0.4551, (1.744, 44.85)),  # 10
    (-2.1137, 0.034, None),
    (-3.4294, 0.35, (1.666, 20.37)),
    (-3.7777, 0.279, None),
    (-4.4742, 0.5, (1.546, 56.11)),
    (2.555, 0.6304, None),  # 15
    (INF, 0.21, (1.516, 56.11)),
    (INF, 0.1675, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.3325, 4.2125e-03, -3.3195e-02, -2.9426e-03, 9.4868e-03, -2.3601e-03, 0.0, 0.0),
    2: (-9.3359, 5.6682e-02, -1.1857e-01, 7.8216e-02, -2.3832e-02, 2.5499e-03, 0.0, 0.0),
    3: (-17.6063, 1.171e-01, -9.2202e-02, 6.4348e-02, -8.4102e-03, -1.4146e-02, 7.292e-03, -1.0767e-03),
    4: (99.0, -1.6973e-02, 7.5507e-02, -1.4263e-01, 1.4141e-01, -8.1925e-02, 2.678e-02, -3.8082e-03),
    6: (-14.6601, -4.0241e-02, 9.7083e-02, -2.0962e-01, 2.5267e-01, -1.8404e-01, 7.845e-02, -1.4877e-02),
    7: (1.0973, -8.5142e-02, 5.0245e-02, -4.4159e-02, 1.1568e-02, 1.4104e-02, -1.1281e-02, 2.6108e-03),
    8: (-67.796, -1.8938e-02, -1.2362e-03, 1.217e-02, -6.2751e-02, 9.0064e-02, -6.5696e-02, 1.9176e-02),
    9: (-99.0, -4.5024e-02, 1.212e-03, -1.8146e-02, 3.4104e-03, 5.8017e-03, -7.006e-03, 2.1692e-03),
    10: (0.0, -4.3723e-02, -4.5511e-02, 8.7529e-03, 4.6436e-03, 5.6724e-04, -7.9792e-04, 7.9569e-05),
    11: (-0.2861, -1.863e-01, 3.329e-01, -3.1158e-01, 1.682e-01, -4.6817e-02, 5.7155e-03, -1.6943e-04),
    12: (-21.851, -3.454e-01, 5.4635e-01, -4.2615e-01, 1.9847e-01, -5.7028e-02, 9.1355e-03, -6.124e-04),
    13: (-0.19, -6.6738e-02, 7.7769e-02, -2.4667e-02, 3.2843e-04, 1.3043e-03, -2.6278e-04, 1.7034e-05),
    14: (-0.0899, -1.5037e-01, 8.3445e-02, -2.1394e-02, 3.4341e-03, -3.4939e-04, 1.6887e-05, 0.0),
    15: (-14.3222, -6.4027e-02, 2.5784e-02, -7.7388e-03, 1.4592e-03, -1.7829e-04, 1.3245e-05, -4.5607e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10996435B2/embodiment-7")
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
