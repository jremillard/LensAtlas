"""Zoom lens, 9 elements, 36.041 to 78.803 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (11.5398, 7.275326),
    2: (5.2098, 24.265859),
    3: (1.5758, 45.592577),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (18.383, 2.6, 1.62041),  # 1
        (31.532, 2.3, None),
        (-21.529, 3.0, 1.80411),
        (12.819, 4.0, 1.54814),
        (-25.178, 1.3, None),  # 5
        (31.724, 4.0, 1.51823),
        (-11.5, 1.0, 1.7552),
        (-16.367, 3.681, None),
        (-100.0, 2.5, 1.67025),
        (-45.539, d10, None),  # 10
        (-100.0, 3.0, 1.7495),
        (-17.438, 0.5, None),
        (-20.581, 1.2, 1.80411),
        (-167.872, 4.5, None),
        (-14.0, 1.3, 1.80411),  # 15
        (-60.141, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-3")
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
