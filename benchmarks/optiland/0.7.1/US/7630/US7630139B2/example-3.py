"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d21, d23, d27
    1: (15.604, 0.5699, 3.3071, 7.9513, 1.2577, 0.501744),
    2: (6.9224, 9.9838, 2.5748, 4.4818, 4.7272, 0.503304),
    3: (0.6458, 17.8352, 1.0, 0.9852, 8.2238, 0.508285),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.3717e-05, -5.6183e-07, 4.0949e-09, -3.9349e-11),
    21: (0.0, 0.0013083, 4.7871e-05, -2.666e-06, 3.7075e-07),
    24: (0.0, -0.0073547, 0.001381, -8.353e-05, 1.6501e-06),
    25: (0.0, -0.013377, 0.0024865, -0.00015059, 3.0003e-06),
}  # fmt: skip


def rows(d7, d12, d15, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (60.443, 0.7, 1.85135),  # 1
        (11.737, 4.0, None),
        (INF, 15.5, 1.90366),
        (INF, 0.1, None),
        (22.882, 1.69, 1.94595),  # 5
        (165.032, 0.6, 1.7552),
        (16.99, d7, None),
        (22.942, 2.57, 1.62299),
        (-12.475, 0.6, 1.84666),
        (-44.4, 0.1, None),  # 10
        (22.982, 1.62, 1.72916),
        (-54.967, d12, None),
        (-12.239, 0.6, 1.7433),
        (4.115, 2.77, 1.84666),
        (7.704, d15, None),  # 15
        (INF, 0.5, None),
        (5.227, 5.0, 1.497),
        (-5.774, 0.4, 1.8061),
        (-22.621, 0.1, None),
        (12.341, 1.11, 1.58913),  # 20
        (-18.637, d21, None),
        (-12.577, 0.4, 1.6968),
        (15.069, d23, None),
        (-78.636, 1.45, 1.607),
        (-11.204, 0.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630139B2/example-3")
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
