"""Zoom lens, 10 elements, 1 to 1.586 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d16, d17, d21
    1: (1.11562, 0.03637, 0.2294, 1.217116),
    2: (0.16443, 0.235, 0.03077, 1.614229),
}


def rows(d10, d16, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (2.10896, 0.06435, 1.8061),  # 1
        (0.9047, 0.22807, None),
        (5.026, 0.16786, 1.61293),
        (-1.73211, 0.0056, None),
        (-1.89286, 0.04196, 1.713),  # 5
        (1.27556, 0.11095, None),
        (1.46504, 0.09792, 1.71736),
        (1.86587, 0.0028, None),
        (1.30302, 0.1119, 1.74077),
        (2.85805, d10, None),  # 10
        (26.66649, 0.08393, 1.713),
        (-4.38342, 0.0028, None),
        (1.59713, 0.08393, 1.713),
        (4.14978, 0.0028, None),
        (0.83574, 0.12589, 1.713),  # 15
        (4.19642, d16, None),
        (INF, d17, None),
        (-3.2541, 0.09745, 1.8061),
        (0.63899, 0.19795, None),
        (1.98222, 0.10351, 1.713),  # 20
        (-1.20997, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4299453A/table")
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
print(json.dumps(out))
