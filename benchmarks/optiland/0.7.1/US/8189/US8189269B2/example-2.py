"""Zoom lens, 15 elements, 203 to 485 mm, f/3.92 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d16, d21, d26
    1: (74.455, 46.821, 0.2, 32.182, 46.633655),
    2: (96.231, 27.971, 6.672, 20.741, 70.475177),
    3: (131.721, 14.938, 13.126, 0.2, 97.565765),
}


def rows(d5, d12, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (347.4248, 2.2, 1.882997),  # 1
        (146.0225, 11.4567, 1.49782),
        (-562.8397, 0.2, None),
        (143.3073, 9.434, 1.49782),
        (-5914.973, d5, None),  # 5
        (-103.3794, 3.8878, 1.592701),
        (-64.4995, 1.0, None),
        (-84.9358, 1.5, 1.882997),
        (61.7704, 3.6004, 1.784723),
        (2004.3015, 8.6533, None),  # 10
        (-34.6015, 2.6259, 1.5168),
        (-39.7969, d12, None),
        (169.6277, 7.0348, 1.699998),
        (-54.313, 2.0, 1.86074),
        (-86.0482, 0.2, None),  # 15
        (INF, d16, None),
        (125.8628, 2.9436, 1.49782),
        (962.3746, 0.2, None),
        (82.9966, 5.6727, 1.48749),
        (-102.7506, 2.0, 1.882997),  # 20
        (1126.4921, d21, None),
        (61.9956, 1.2, 1.882997),
        (32.1728, 19.0123, None),
        (-153.3232, 1.5, 1.7859),
        (27.2143, 5.4404, 1.85026),  # 25
        (2940.9598, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8189269B2/example-2")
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
