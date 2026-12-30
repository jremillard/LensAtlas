"""Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15, d21
    1: (2.81, 15.47, 3.72, 37.979228),
    2: (14.66, 6.64, 3.11, 51.427863),
    3: (33.88, 1.19, 2.54, 63.940813),
}


def rows(d4, d10, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (71.808, 1.8, 1.84666),  # 1
        (45.451, 0.59, None),
        (49.827, 6.51, 1.7725),
        (1298.844, d4, None),
        (58.773, 1.5, 1.60311),  # 5
        (13.827, 6.67, None),
        (-49.069, 1.3, 1.804),
        (29.327, 0.37, None),
        (23.437, 3.01, 1.80518),
        (211.349, d10, None),  # 10
        (INF, 1.0, None),
        (14.977, 3.55, 1.651),
        (-267.84, 1.59, None),
        (-16.323, 1.5, 1.80518),
        (-82.655, d15, None),  # 15
        (-168.186, 4.0, 1.60717),
        (-15.887, 0.62, None),
        (43.236, 4.92, 1.48749),
        (-39.963, 2.83, None),
        (-11.847, 1.6, 1.834),  # 20
        (-24.372, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6822807B2/embodiment-4")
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
