"""Zoom projection lens, 1.4 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d17
    1: (0.419, 0.004, 0.168, 0.417),
    2: (0.251, 0.033, 0.303, 0.422),
    3: (0.117, 0.077, 0.425, 0.39),
}


def rows(d7, d11, d14, d17):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (1.991, 0.092, 1.834),  # 1
        (16.98, 0.241, None),
        (INF, 0.041, 1.497),
        (0.719, 0.242, None),
        (-1.261, 0.038, 1.64769),  # 5
        (2.826, 0.05, 1.83481),
        (INF, d7, None),
        (2.265, 0.105, 1.755),
        (-2.265, 0.157, None),
        (0.793, 0.076, 1.804),  # 10
        (3.239, d11, None),
        (0.716, 0.105, 1.6516),
        (-1.715, 0.032, 1.69895),
        (0.434, d14, None),
        (-1.305, 0.029, 1.6516),  # 15
        (0.464, 0.107, 1.801),
        (-7.812, d17, None),
        (-0.56, 0.035, 1.7552),
        (6.234, 0.021, None),
        (-4.621, 0.103, 1.804),  # 20
        (-0.693, 0.004, None),
        (2.724, 0.074, 1.804),
        (-3.441, 0.022, None),
        (1.059, 0.154, 1.618),
        (INF, 0.117, None),  # 25
        (INF, 0.55, 1.51633),
        (INF, 0.08558643, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989940B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
