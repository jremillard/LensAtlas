"""Zoom lens, 11 elements, 1 to 23.424 mm, f/1.9 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.28, 8.2, 2.236, 1.479, 0.234827),
    2: (5.386, 3.094, 1.066, 2.648, 0.239126),
    3: (8.173, 0.307, 3.247, 0.468, 0.265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.0020857, 0.0017016, -0.00047916, 0.00016591),
    13: (0.0, 0.0018399, 0.0038861, -9.9923e-06, -5.5551e-05),
    14: (0.0, -0.0042215, 0.0024951, 0.00036388, -0.00026067),
    17: (0.0, 0.0058959, 0.0033725, -0.00059961, 0.0),
    19: (0.0, 0.0057963, -0.019743, 0.043171, -0.024693),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (25.681, 0.384, 1.84666),  # 1
        (8.968, 1.295, 1.6968),
        (-76.806, 0.058, None),
        (8.277, 0.768, 1.8042),
        (23.057, d5, None),  # 5
        (23.057, 0.165, 1.90366),
        (2.51, 0.837, None),
        (-2.898, 0.173, 1.8042),
        (4.398, 0.539, 1.94595),
        (-14.884, d10, None),  # 10
        (INF, 0.422, None),
        (3.159, 1.075, 1.58313),
        (6.679, d13, None),
        (4.036, 0.588, 1.6935),
        (-10.484, 0.173, 1.92286),  # 15
        (10.504, 0.493, 1.48749),
        (-4.017, d17, None),
        (89.642, 0.384, 1.5247),
        (-36.902, 1.152, None),
        (INF, 0.655, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542212B2/embodiment-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
