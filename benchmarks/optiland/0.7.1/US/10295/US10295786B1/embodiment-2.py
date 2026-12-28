"""US10295786B1/embodiment-2: miniature camera lens, 7 elements, 3.896 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.896 / 2.05
HALF_FIELD = 37.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (2.831, 0.18, (1.76, 29.23)),
    (2.297, 0.102, None),
    (2.921, 0.574, (1.5445, 55.99)),
    (-11.55, 0.03, None),  # 5
    (3.043, 0.199, (1.6713, 19.24)),
    (2.629, 0.4, None),
    (12.566, 0.52, (1.6713, 19.24)),
    (4.618, 0.347, None),
    (-11.995, 1.049, (1.5352, 56.12)),  # 10
    (-1.113, 0.02, None),
    (9.931, 0.559, (1.741, 52.64)),
    (6.619, 0.1, None),
    (6.131, 0.445, (1.5388, 56.07)),
    (1.262, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.223, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.2338, -2.0302e-02, -8.3139e-03, 1.7146e-03, 3.7722e-03, -1.9471e-03, -1.8631e-03, 0.0),
    3: (-0.86154, -6.6515e-03, -3.4106e-03, 1.4244e-02, 7.3108e-03, -7.7741e-03, 8.8356e-03, 0.0),
    4: (-6.1896, -1.2211e-02, -9.6646e-03, -1.3834e-02, 2.5325e-03, 1.0869e-02, -6.4371e-03, 0.0),
    5: (113.03, -6.9671e-02, -6.8285e-03, -1.1567e-02, 1.6998e-03, 2.1469e-03, -4.8884e-03, 2.128e-04),
    6: (0.0, -4.6002e-03, 1.8587e-03, 3.0943e-03, -7.7953e-03, -1.7763e-03, 4.3598e-04, 1.7123e-04),
    7: (0.0, -4.9338e-03, 7.0263e-03, 8.1424e-04, -2.0552e-03, -4.6169e-03, -2.1764e-04, 7.9584e-04),
    8: (32.972, -1.1047e-01, -1.0277e-02, -6.6687e-03, 1.0002e-02, 6.7715e-03, 6.585e-04, -1.8875e-03),
    9: (8.3069, -7.5653e-02, -5.4587e-03, -1.0624e-03, -7.5067e-04, 4.1036e-04, 0.0, 0.0),
    10: (33.963, -1.6838e-03, 1.3139e-02, -8.8125e-03, 1.7093e-05, 4.9239e-04, 0.0, 0.0),
    11: (-3.0111, -6.7252e-02, 2.0339e-02, -2.1661e-03, 4.5312e-04, 0.0, 0.0, 0.0),
    12: (10.995, -1.9198e-02, 1.5855e-03, -4.0469e-07, -5.013e-05, 0.0, 0.0, 0.0),
    13: (-2.0471, -2.3549e-03, -7.8656e-05, -1.1712e-05, -3.4492e-06, 0.0, 0.0, 0.0),
    14: (-0.038834, 3.0863e-04, -2.2647e-04, -8.2881e-06, 2.5109e-06, 0.0, 0.0, 0.0),
    15: (-5.2639, -1.0131e-02, 1.9614e-03, -2.1586e-04, 7.5208e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295786B1/embodiment-2")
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
