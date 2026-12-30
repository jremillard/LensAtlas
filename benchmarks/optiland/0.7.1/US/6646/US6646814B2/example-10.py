"""Zoom lens, 13 elements, 9.16 to 35.299 mm, f/2.05 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d24, d30
    1: (1.1753, 31.0299, 12.7237, 6.8068, 4.4949, 1.24),
    2: (18.2721, 13.933, 7.4591, 9.7056, 6.8606, 1.24),
    3: (29.9465, 2.2587, 1.4564, 11.9414, 10.6275, 1.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -3.3474e-05, 4.0384e-08, -9.4709e-10, 6.9086e-12),
    23: (0.0, -2.328e-05, -1.4055e-08, 2.9472e-10, -1.4473e-12),
}  # fmt: skip


def rows(d5, d12, d13, d19, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (58.0731, 2.8, 1.84666),  # 1
        (41.1526, 8.3181, 1.618),
        (143.3564, 0.2, None),
        (52.0209, 5.0104, 1.60311),
        (113.2265, d5, None),  # 5
        (54.2533, 1.8721, 1.72916),
        (12.7296, 6.7529, None),
        (-95.8791, 2.4875, 1.84666),
        (57.86, 3.0164, None),
        (-96.103, 1.25, 1.48749),  # 10
        (20.952, 6.0, 1.80518),
        (-684.6836, d12, None),
        (INF, d13, None),
        (25.1714, 2.55, 1.80518),
        (37.7119, 2.6185, None),  # 15
        (21.7475, 3.6553, 1.6935),
        (-46.9959, 0.15, None),
        (41.4814, 0.8673, 1.80518),
        (16.2748, d19, None),
        (-11.3667, 1.0361, 1.80518),  # 20
        (-22.5399, 3.3249, 1.618),
        (-13.0258, 0.15, None),
        (35.7013, 4.3145, 1.497),
        (-24.9352, d24, None),
        (INF, 17.0, 1.51633),  # 25
        (INF, 1.0, None),
        (INF, 1.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.523),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6646814B2/example-10")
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
