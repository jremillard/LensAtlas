"""Zoom lens, 10 elements, 29.02 to 86.85 mm, f/4 to 6. Optiland 0.7.1.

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
    1: (2.81, 15.24, 3.09, 38.018575),
    2: (14.72, 6.44, 2.5, 51.594116),
    3: (34.49, 1.01, 2.0, 64.455175),
}


def rows(d4, d10, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (76.715, 1.8, 1.84666),  # 1
        (48.416, 0.56, None),
        (53.139, 6.3, 1.7725),
        (3415.651, d4, None),
        (50.294, 1.5, 1.60311),  # 5
        (13.937, 6.98, None),
        (-36.841, 1.3, 1.804),
        (25.685, 0.1, None),
        (21.793, 3.3, 1.7552),
        (-213.53, d10, None),  # 10
        (INF, 1.0, None),
        (14.659, 3.6, 1.6516),
        (-164.929, 1.65, None),
        (-15.914, 1.5, 1.80518),
        (-95.389, d15, None),  # 15
        (-274.914, 4.5, 1.60717),
        (-15.596, 1.51, None),
        (50.089, 3.44, 1.48749),
        (-30.085, 2.46, None),
        (-11.818, 1.6, 1.83481),  # 20
        (-27.495, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6822807B2/embodiment-5")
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
