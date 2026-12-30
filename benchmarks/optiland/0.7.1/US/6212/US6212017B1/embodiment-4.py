"""Zoom lens, 12 elements, 34.5 to 70 mm, f/4.3 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d23
    1: (4.39, 12.65, 38.5),
    2: (16.64, 7.14, 44.09),
    3: (23.59, 2.09, 52.05),
}


def rows(d5, d12, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (217.901, 1.5, 1.84666),  # 1
        (89.378, 5.89, 1.65844),
        (-464.394, 0.1, None),
        (38.347, 5.0, 1.6968),
        (54.807, d5, None),  # 5
        (69.474, 1.1, 1.8044),
        (15.035, 7.85, None),
        (1001.82, 5.26, 1.74077),
        (-14.511, 1.2, 1.783),
        (44.447, 0.1, None),  # 10
        (24.082, 2.6, 1.84666),
        (46.226, d12, None),
        (INF, 1.2, None),
        (17.708, 5.0, 1.48749),
        (-17.064, 0.36, None),  # 15
        (-15.159, 1.1, 1.62004),
        (-130.787, 6.12, None),
        (-188.532, 2.67, 1.618),
        (-20.102, 0.15, None),
        (107.024, 4.14, 1.7725),  # 20
        (-44.701, 3.45, None),
        (-14.926, 1.0, 1.70035),
        (-723.881, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6212017B1/embodiment-4")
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
