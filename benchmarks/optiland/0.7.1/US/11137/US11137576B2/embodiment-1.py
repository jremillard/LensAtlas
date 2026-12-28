"""US11137576B2/embodiment-1: wide-angle lens, 8 elements, 1.32 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.32 / 1.8
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.755, 0.361, (1.525, 58)),  # 1
    (6.634, 0.167, None),
    (1.574, 0.475, (1.639, 23.2)),
    (2.506, 0.419, None),
    (INF, -0.001, None),  # 5: stop
    (2.775, 0.379, (1.544, 56)),
    (-2.13, 0.14, None),
    (11.544, 0.573, (1.544, 56)),
    (-1.037, 0.135, None),
    (-0.365, 0.224, (1.669, 19.4)),  # 10
    (-0.734, 0.01, None),
    (0.826, 0.369, (1.544, 56)),
    (1.385, 0.064, None),
    (1.099, 0.188, (1.544, 56)),
    (2.022, 0.033, None),  # 15
    (0.776, 0.204, (1.525, 58)),
    (0.64, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.199, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-12.701, 1.7908e-01, -1.1544e-01, 5.4239e-02, -1.5813e-02, 2.6119e-03, -1.799e-04, 0.0),
    2: (17.624, 9.7363e-02, 5.5692e-01, -1.0787e+00, 9.9959e-01, -4.6322e-01, 8.6843e-02, 0.0),
    3: (-3.4765, -1.8447e-01, 1.1999e+00, -2.4851e+00, 2.8668e+00, -1.7181e+00, 4.0162e-01, 0.0),
    4: (-11.01, 2.4205e-01, 5.4685e-01, -1.7353e+00, 3.5037e+00, -1.4665e+00, 2.8336e-01, 0.0),
    6: (11.722, -1.5448e-01, 3.8042e-02, -4.0552e+00, 1.3043e+01, -3.0901e+01, -8.2589e+00, 0.0),
    7: (-83.672, -1.3364e+00, 4.3992e+00, -1.7979e+01, 4.0853e+01, -4.3794e+01, 0.0, 0.0),
    8: (90.0, -3.8069e-01, -8.3906e-01, 2.3329e+00, -5.7435e+00, 1.2202e+01, 0.0, 0.0),
    9: (-1.0398, 1.9961e-01, -2.7223e+00, 1.1085e+01, -2.7227e+01, 3.1613e+01, -1.326e+01, 0.0),
    10: (-2.8846, -2.9211e-01, 1.2726e+00, 2.7402e+00, -2.1871e+01, 4.3372e+01, -4.0677e+01, 1.5652e+01),
    11: (-0.97583, 6.1633e-01, -1.9001e-01, 1.2288e+00, -3.6564e+00, 3.988e+00, -1.866e+00, 3.123e-01),
    12: (-9.1911, 1.659e-01, -5.9776e-01, 1.0347e+00, -1.1771e+00, 7.0834e-01, -2.0439e-01, 2.2453e-02),
    13: (-0.77191, 1.5556e-01, -1.9203e+00, 3.3479e+00, -2.823e+00, 1.2494e+00, -2.7728e-01, 2.4303e-02),
    14: (-22.984, 8.6346e-01, -3.176e+00, 4.4589e+00, -3.2367e+00, 1.2724e+00, -2.5653e-01, 2.0767e-02),
    15: (-90.0, 3.2018e-01, -2.7506e-01, -4.9454e-02, 1.9316e-01, -1.1664e-01, 2.9349e-02, -2.7058e-03),
    16: (-5.057, -1.9054e-01, 1.5336e-01, -1.1769e-01, 7.364e-02, -3.0249e-02, 6.5013e-03, -5.4176e-04),
    17: (-3.1464, -2.0561e-01, 5.7775e-02, -1.7788e-02, 2.0568e-02, -1.0568e-02, 2.2048e-03, -1.6456e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137576B2/embodiment-1")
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
