"""Zoom lens, 10 elements, 28.8 to 80.64 mm, f/3.55 to 7.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d20
    1: (19.6515, 8.2689, 12.543962),
    2: (9.7382, 4.7129, 26.373073),
    3: (1.28, 2.432, 52.315211),
}


def rows(d4, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-123.6917, 1.408, 1.84042),  # 1
        (20.4097, 3.712, None),
        (24.1357, 3.84, 1.80458),
        (53.427, d4, None),
        (25.4859, 5.248, 1.6228),  # 5
        (-27.0629, 1.024, 1.86074),
        (-46.7967, 2.432, None),
        (15.37, 2.944, 1.67025),
        (82.367, 0.512, None),
        (-90.5145, 1.024, 1.84042),  # 10
        (15.7943, 0.64, None),
        (22.8763, 5.12, 1.60311),
        (-43.0867, 0.64, None),
        (INF, 2.816, None),
        (-78.1088, 1.152, 1.77279),  # 15
        (70.9341, d16, None),
        (-150.1146, 3.328, 1.61293),
        (-20.398, 2.56, None),
        (-11.9349, 1.28, 1.77279),
        (-29.0633, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5867325A/embodiment-13")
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
