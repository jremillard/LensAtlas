"""US10330896B2/embodiment-1: miniature camera lens, 7 elements, 4.152 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.152 / 1.78
HALF_FIELD = 39.585

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.232, None),  # 1: stop
    (2.214, 0.65, (1.5462, 55.95)),
    (25.218, 0.04, None),
    (4.199, 0.266, (1.658, 21.49)),
    (2.646, 0.518, None),  # 5
    (-5.06, 0.332, (1.658, 21.49)),
    (-7.17, 0.036, None),
    (10.564, 0.515, (1.5462, 55.95)),
    (-32.568, 0.466, None),
    (-57.468, 0.676, (1.5462, 55.95)),  # 10
    (-1.353, 0.055, None),
    (-13.307, 0.426, (1.7274, 24.59)),
    (-109.75, 0.352, None),
    (-5.062, 0.252, (1.7273, 51.31)),
    (2.236, 0.5, None),  # 15
    (INF, 0.21, (1.5187, 64.17)),
    (INF, 0.329, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.12845, 1.1069e-02, -8.3201e-04, 9.6461e-05, 1.5351e-03, 2.8998e-04, -7.702e-04, 1.3623e-04),
    3: (-99.002, -1.0732e-02, 2.0569e-03, -2.6831e-04, 2.7344e-04, 5.6562e-04, 6.7916e-04, -1.4652e-03),
    4: (-21.613, -3.4435e-02, -1.0181e-02, 6.9613e-03, -1.5043e-04, 3.1532e-03, 4.4084e-04, -2.7602e-03),
    5: (-8.0647, -1.4206e-02, -1.8973e-02, -2.1084e-03, -2.2059e-03, 3.2003e-03, 2.6172e-03, -5.0175e-03),
    6: (14.526, -3.3381e-02, -3.8433e-02, -3.2721e-02, 7.3435e-03, 8.5875e-03, -9.3873e-03, 4.524e-03),
    7: (25.506, -1.6137e-02, -3.9031e-02, 7.1882e-03, 7.4171e-03, -5.316e-04, -1.5983e-03, 9.3548e-04),
    8: (30.306, -5.1769e-02, 1.2798e-02, 1.3267e-03, 1.6598e-04, 9.9572e-05, -6.2882e-05, 4.9487e-05),
    9: (-98.995, -6.8421e-02, 2.4199e-03, 2.6375e-03, -1.9047e-04, -2.8132e-04, 4.4739e-05, 1.6304e-04),
    10: (-65.117, -4.0552e-02, 1.3452e-03, 1.4632e-04, -1.1344e-03, 1.3241e-04, 8.6931e-05, -5.8684e-06),
    11: (-3.753, -3.439e-02, 1.7574e-02, -1.0902e-03, -4.2748e-04, -2.104e-05, 1.2802e-05, -6.8106e-07),
    12: (4.9875, -1.4565e-02, -1.4465e-04, 3.441e-04, 5.1104e-07, -3.3794e-05, 2.8406e-07, 1.0508e-06),
    13: (-99.0, -8.7542e-03, 1.3625e-04, 7.489e-05, 7.7242e-06, -7.5005e-07, -1.0891e-07, 2.4114e-08),
    14: (1.1723, -3.6177e-03, 2.3234e-03, 4.1545e-05, -1.3843e-05, -1.1074e-06, -1.3045e-08, 1.2793e-08),
    15: (-14.09, -2.55e-02, 4.2959e-03, -5.1245e-04, 2.0211e-05, 1.1157e-06, 1.5151e-08, -1.1501e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330896B2/embodiment-1")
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
