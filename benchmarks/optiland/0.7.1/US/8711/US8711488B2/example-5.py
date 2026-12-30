"""Zoom lens, 6 elements, 4.342 to 12.017 mm, f/2.94 to 5.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.19, 9.5, 2.5),
    2: (3.23, 3.379, 6.58),
    3: (1.18, 1.539, 10.471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.163775, 9.937235e-05, -3.248547e-06, 5.6472e-08, -1.959847e-10, 0.0, 0.0, 0.0),
    2: (-0.09452414, 9.470215e-05, 1.178253e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (4.252497, -0.0001051598, -1.515e-05, -6.622635e-07, -1.677425e-08, 1.845039e-10, 0.0, 0.0),
    6: (-0.3537139, -0.0001445196, -2.129121e-06, 1.644866e-07, 1.162461e-08, 0.0, 0.0, 0.0),
    10: (-0.7167749, 0.001512412, 3.603297e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-2.704508, -0.0002074347, -6.190862e-05, -1.491898e-05, -3.398433e-06, 0.0, 0.0, 0.0),
    13: (0.9074216, 0.001917555, 0.0003178066, 1.091077e-05, -4.411835e-06, -3.422084e-06, -1.14536e-06, 3.333784e-07),
    14: (-36.12189, -0.002213052, 8.538079e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-43.16267, -0.002753232, 4.283014e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (15.711, 0.8, 1.5247),  # 1
        (7.45, 3.2, None),
        (INF, 7.8, 1.84666),
        (INF, d4, None),
        (-24.818, 0.7, 1.59201),  # 5
        (8.093, 0.5, None),
        (9.649, 1.2, 1.6209),
        (16.45, d8, None),
        (INF, 0.13, None),
        (3.097, 2.0, 1.497),  # 10
        (-12.858, 0.0288, None),
        (7.514, 0.65, 1.585),
        (3.354, d13, None),
        (-19.36, 1.13, 1.5247),
        (-12.429, 0.4, None),  # 15
        (INF, 0.4, 1.51633),
        (INF, 5.3186, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8711488B2/example-5")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
print(json.dumps(out))
