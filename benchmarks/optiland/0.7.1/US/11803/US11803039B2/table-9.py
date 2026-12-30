"""Wide-angle lens, 6 elements, 2.255 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.10539

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-36.322, 0.17116, -0.10359, 0.050512, -0.017689, 0.0042699, -0.00069237, 7.1994e-05, -4.328e-06, 1.1394e-07),
    3: (55.82, 0.28683, -0.18132, 0.1302, -0.079526, 0.0401, -0.015371, 0.0037569, -0.0005004, 2.7512e-05),
    4: (-27.905, 0.4975, -1.5723, 3.7025, -6.795, 7.9964, -5.7712, 2.5099, -0.61005, 0.063978),
    5: (-6.0002, 0.035197, -0.20097, 0.82281, -3.7414, 9.2523, -13.521, 12.226, -6.377, 1.487),
    7: (0.0, 0.01094, 0.093027, -0.78873, 3.2955, -7.7018, 10.338, -7.7477, 2.9938, -0.46452),
    8: (-11.73, -0.14226, 0.32163, -1.9518, 7.5958, -19.09, 30.386, -29.475, 15.829, -3.5696),
    9: (0.0, -0.40686, 0.6572, -1.2997, 1.3634, 0.13182, -2.9167, 4.3147, -2.8384, 0.73047),
    10: (-83.628, -0.17435, 0.037647, 0.28354, -0.63873, 0.73451, -0.51155, 0.21728, -0.052047, 0.0054198),
    11: (-93.936, -0.10271, -0.026167, 0.1118, -0.039524, -0.045524, 0.050879, -0.021701, 0.0043826, -0.00034272),
    12: (-3.69, -0.21468, 0.22338, -0.16724, 0.047907, 0.036656, -0.035288, 0.011886, -0.0018561, 0.00011292),
    13: (-7.8052, -0.40131, 0.27746, -0.11539, 0.031155, -0.0054511, 0.00060331, -3.9702e-05, 1.343e-06, -1.5399e-08),
    14: (-4.4537, -0.17147, 0.09436, -0.032507, 0.0072111, -0.0010509, 9.874e-05, -5.6996e-06, 1.8318e-07, -2.5074e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -2.302, None),  # 1
    (-3.458, 0.25, 1.5346),
    (18.937, 1.488, None),
    (1.815, 0.25, 1.6153),
    (3.053, 0.314, None),  # 5
    (INF, 0.077, None),  # 6: stop
    (4.473, 0.521, 1.5267),
    (-3.336, 0.373, None),
    (21.374, 0.25, 1.67),
    (3.254, 0.154, None),  # 10
    (7.005, 0.934, 1.5444),
    (-1.851, 0.273, None),
    (1.523, 0.509, 1.5876),
    (0.846, 0.738, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.199, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11803039B2/table-9")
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
