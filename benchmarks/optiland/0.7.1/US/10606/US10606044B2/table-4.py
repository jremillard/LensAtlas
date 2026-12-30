"""Zoom lens, 19 elements, 28.8615 to 72.7476 mm, f/2.9003 to 2.912. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30
    1: (3.4266, 12.9613, 8.3455, 35.3233),
    2: (13.8084, 5.7232, 3.4872, 46.5242),
    3: (34.878, 0.5004, 1.1191, 57.5264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 9.2161e-06, -1.61619e-10, 2.55874e-11, -9.47994e-14, 3.34149e-16),
    14: (0.0, -3.6515e-06, -1.82836e-08, 7.95403e-11, -3.10116e-13, 0.0),
    28: (0.0, -1.91716e-05, -3.37346e-08, 9.83411e-11, -6.77413e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (273.7418, 0.8, 1.92286),  # 1
        (127.6778, 4.3414, 1.618),
        (1159.8271, 0.2, None),
        (54.6742, 5.354, 1.6968),
        (120.5502, d5, None),  # 5
        (92.7077, 0.3, 1.5146),
        (68.4825, 1.0, 1.72916),
        (17.2217, 6.5362, None),
        (-52.368, 0.8, 1.60562),
        (20.8717, 5.5815, 1.76182),  # 10
        (-123.0575, 6.4748, None),
        (-18.2473, 0.8, 1.6968),
        (-29.4806, 0.2, 1.5146),
        (-29.4806, d14, None),
        (INF, 1.0, None),  # 15
        (58.9832, 1.0, 1.92286),
        (36.2082, 10.3244, 1.497),
        (-20.6322, 0.8, 1.8042),
        (-41.7816, 0.2, None),
        (110.8326, 2.3985, 1.92286),  # 20
        (-1243.0628, d21, None),
        (34.019, 10.6864, 1.59282),
        (-37.301, 0.8, 1.90366),
        (-63.6616, 1.554, None),
        (31.0017, 0.8753, 1.8042),  # 25
        (15.9071, 6.1139, 1.497),
        (33.4745, 5.6357, None),
        (-122.8934, 0.2, 1.5146),
        (-72.3046, 1.0, 1.48749),
        (-206.0011, d30, None),  # 30
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10606044B2/table-4")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
