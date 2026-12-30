"""Zoom lens, 10 elements, 1 to 2 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d14, d20
    1: (0.0452, 0.5866, 0.584, 1.18385),
    2: (0.6149, 0.0794, 0.5215, 1.186502),
}


def rows(d4, d10, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (1.2951, 0.0619, 1.8052),  # 1
        (0.8635, 0.0813, None),
        (0.905, 0.3081, 1.67),
        (INF, d4, None),
        (-11.9533, 0.0465, 1.717),  # 5
        (0.5006, 0.1613, None),
        (-0.958, 0.0387, 1.7212),
        (11.836, 0.0039, None),
        (1.177, 0.0774, 1.8052),
        (-2.833, d10, None),  # 10
        (0.7287, 0.0387, 1.7212),
        (0.5445, 0.0126, None),
        (0.8256, 0.0665, 1.6779),
        (11.3668, d14, None),
        (0.8782, 0.0993, 1.6779),  # 15
        (-0.9042, 0.0954, None),
        (-0.6783, 0.0672, 1.7618),
        (0.9656, 0.0972, None),
        (6.7646, 0.0848, 1.7545),
        (-0.9498, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4231636A/embodiment-2")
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
print(json.dumps(out))
