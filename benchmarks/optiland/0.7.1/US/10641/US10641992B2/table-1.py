"""Miniature camera lens, 7 elements, 4.204 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 2.37296

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1078, 0.0063063, 0.011402, -0.0083356, 0.0056202, 0.0011671, -0.0022435, 0.00098555),
    3: (-246.0383, -0.024676, 0.043406, -0.01281, -0.0077013, 0.0033199, 0.0035587, -0.0017611),
    4: (-33.1179, -0.026121, 0.026747, 0.01004, -0.01868, -0.001082, 0.011167, -0.0049503),
    5: (-10.3084, 0.017493, 0.022866, 0.0047757, -0.0073084, 0.0028145, 0.0014199, 0.00081685),
    6: (-228.9197, -0.0046764, -0.051409, -0.0041808, 0.020405, -0.0068281, -0.024644, 0.015112),
    7: (-214.4519, -0.081029, -0.027488, 0.0071542, -0.0025832, -0.00156, 0.00063675, 0.00016097),
    8: (-73.2785, -0.094913, -0.0088859, 0.0046845, 0.0045908, 0.0010955, -0.0003447, -0.00054633),
    9: (-115.4739, -0.073602, -0.0060568, 0.0041035, 0.0014956, -9.3694e-05, -0.00011519, -6.244e-05),
    10: (-4.3814, -0.040309, -0.028499, -0.0039709, 0.0059779, 0.0016723, -0.00039771, -0.000124),
    11: (-2.2628, -0.045639, -0.00080644, -0.0015164, 0.00095187, 0.00049905, 9.2572e-05, -5.5701e-05),
    12: (229.8218, -0.047424, 0.010506, 7.9537e-05, -0.0013655, 0.00010804, 2.3326e-05, 1.3278e-06),
    13: (-71.4056, -0.00090897, -0.0045644, 0.0002042, 4.9429e-05, 2.6967e-06, -1.0234e-07, -7.5576e-08),
    14: (5.0157, -0.014736, 0.0033678, 1.2506e-05, -1.8037e-05, -4.0277e-07, 7.0534e-08, 2.0538e-09),
    15: (-8.7881, -0.033506, 0.0049808, -0.00055969, 2.5486e-05, 6.3059e-07, -1.1893e-08, -5.2663e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.888, 0.439, 1.5441),  # 1
    (INF, 0.158, 1.5441),  # 2: stop
    (5.873, 0.081, None),
    (2.788, 0.256, 1.7727),
    (2.165, 0.524, None),  # 5
    (-85.068, 0.361, 1.5441),
    (18.652, 0.03, None),
    (4.735, 0.3, 1.8012),
    (6.787, 0.321, None),
    (-7.08, 0.852, 1.5352),  # 10
    (-1.307, 0.032, None),
    (-30.663, 0.398, 1.5855),
    (13.027, 0.455, None),
    (-7.821, 0.349, 1.5352),
    (2.001, 0.5, None),  # 15
    (INF, 0.21, 1.5168),
    (INF, 0.242, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10641992B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=39.485)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
