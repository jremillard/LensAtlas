"""US10641996B2/embodiment-3: miniature camera lens, 6 elements, 4.262 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.262 / 1.82
HALF_FIELD = 37.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1: stop
    (1.63757, 0.595, (1.5441, 56.04)),
    (4.15668, 0.039, None),
    (4.38406, 0.235, (1.6614, 20.41)),
    (2.55654, 0.282, None),  # 5
    (3.07508, 0.441, (1.5441, 56.04)),
    (7.27057, 0.464, None),
    (4.15958, 0.287, (1.6398, 23.27)),
    (3.66436, 0.386, None),
    (6.83702, 0.566, (1.5441, 56.04)),  # 10
    (-4.28035, 0.226, None),
    (10.4412, 0.367, (1.5441, 56.04)),
    (1.42705, 0.35, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.387, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0070126, -8.1439e-03, 2.8159e-02, -7.6472e-02, 9.5502e-02, -6.6254e-02, 1.9086e-02, -2.649e-03, 0.0, 0.0),
    3: (-0.74194, -1.1728e-01, 2.7345e-01, -4.0284e-01, 2.9129e-01, -9.5365e-02, 4.512e-03, 2.2119e-03, 0.0, 0.0),
    4: (-1.1608, -1.7661e-01, 4.2346e-01, -5.5706e-01, 3.9241e-01, -1.0041e-01, -1.2929e-02, 7.2641e-03, 0.0, 0.0),
    5: (0.40591, -1.1549e-01, 3.2312e-01, -4.5718e-01, 4.3911e-01, -2.526e-01, 1.1125e-01, -2.853e-02, 0.0, 0.0),
    6: (0.019904, -6.4129e-02, 3.6747e-02, 3.3107e-02, -2.8092e-01, 4.5766e-01, -3.2528e-01, 9.0532e-02, 0.0, 0.0),
    7: (-10.425, -5.9844e-02, 4.5817e-03, 8.6609e-02, -3.224e-01, 4.1918e-01, -2.61e-01, 6.5242e-02, 0.0, 0.0),
    8: (-1.6736, -1.4568e-01, 1.0422e-02, 1.567e-01, -3.5272e-01, 3.3448e-01, -1.6448e-01, 3.2738e-02, 0.0, 0.0),
    9: (-0.1176, -1.6957e-01, 7.7561e-02, -3.9747e-02, 1.1292e-02, -7.9351e-03, 5.9298e-03, -1.2163e-03, 0.0, 0.0),
    10: (6.7504, -2.9036e-03, -4.4045e-02, -9.7755e-03, 2.652e-02, -2.2877e-02, 6.6684e-03, 4.3169e-04, -3.9579e-04, 3.2796e-05),
    11: (-42.834, 5.4355e-02, -4.3147e-02, 2.6446e-02, -2.1743e-02, 1.0858e-02, -3.0671e-03, 5.1467e-04, -4.9426e-05, 2.1096e-06),
    12: (0.04886, -3.0539e-01, 1.9837e-01, -7.7611e-02, 2.1679e-02, -4.5055e-03, 7.1936e-04, -8.7643e-05, 7.1648e-06, -2.7841e-07),
    13: (-8.3977, -1.5011e-01, 8.468e-02, -3.3087e-02, 7.523e-03, -7.9072e-04, -1.7779e-05, 1.3217e-05, -1.2153e-06, 3.6925e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10641996B2/embodiment-3")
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
