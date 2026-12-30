"""Zoom lens, 18 elements, 19.052 to 268.951 mm, f/3.59 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d28, d31
    1: (1.768, 31.841, 1.576, 7.356, 2.088, 35.034719),
    2: (28.614, 8.815, 6.118, 2.814, 9.323, 60.83838),
    3: (69.445, 2.626, 6.588, 2.343, 1.986, 92.377924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (23.627, 3.4125e-05, -1.0678e-08, 4.3372e-10, -3.4365e-12, 7.5166e-15),
    23: (0.0, -8.0329e-06, -6.8365e-09, -1.4852e-10, 7.2251e-13, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d28, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (81.334, 1.576, 1.84666),  # 1
        (58.713, 8.749, 1.48749),
        (1143.504, 0.131, None),
        (79.732, 5.246, 1.48749),
        (383.047, d5, None),  # 5
        (65.579, 1.182, 1.8042),
        (14.138, 7.109, None),
        (-34.361, 1.182, 1.8042),
        (73.648, 0.131, None),
        (31.477, 4.458, 1.84666),  # 10
        (-44.838, 0.852, None),
        (-27.237, 1.182, 1.7725),
        (INF, d13, None),
        (INF, 1.313, None),
        (22.141, 3.287, 1.618),  # 15
        (53.768, 0.197, 1.5138),
        (91.605, 2.871, None),
        (88.218, 1.182, 1.84666),
        (30.773, 6.094, 1.497),
        (-26.232, d20, None),  # 20
        (-120.734, 1.182, 1.7725),
        (15.355, 4.001, 1.68893),
        (56.639, d23, None),
        (132.608, 3.481, 1.58913),
        (-32.196, 1.231, None),  # 25
        (27.037, 5.698, 1.54814),
        (-25.78, 1.313, 1.92119),
        (-260.537, d28, None),
        (296.776, 1.973, 1.84666),
        (-72.803, 1.182, 1.7725),  # 30
        (35.286, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150450B2/example-7")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
