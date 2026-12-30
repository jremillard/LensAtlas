"""Projection lens, 13 elements, 1 to 1.3798 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d12, d16, d18, d27
    1: (0.39616, 0.21803, 0.14005, 0.22253, 0.000319943),
    2: (0.22796, 0.1613, 0.26279, 0.32472, 0.0003557615),
    3: (0.06659, 0.09282, 0.43604, 0.38132, 0.0003927972),
}


def rows(d8, d12, d16, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (1.1021, 0.18787, 1.5168),  # 1
        (38.3647, 0.00536, None),
        (5.0385, 0.07697, 1.58144),
        (0.5989, 0.19372, None),
        (-2.6629, 0.04881, 1.497),  # 5
        (0.7502, 0.1384, None),
        (0.9125, 0.07646, 1.84666),
        (1.5435, d8, None),
        (8.1098, 0.07462, 1.7433),
        (-2.3253, 0.00563, None),  # 10
        (1.6822, 0.06794, 1.713),
        (51.626, d12, None),
        (INF, 0.31164, None),
        (-4.5885, 0.09928, 1.65844),
        (-0.5298, 0.04506, 1.84666),  # 15
        (-1.0245, d16, None),
        (1.1503, 0.03755, 1.78472),
        (0.7149, d18, None),
        (-0.463, 0.04881, 1.78472),
        (-6.2404, 0.19724, 1.713),  # 20
        (-0.623, 0.00536, None),
        (-5.2543, 0.08069, 1.5168),
        (-1.8611, 0.00563, None),
        (2.9431, 0.14215, 1.84666),
        (-2.4311, 0.43637, None),  # 25
        (INF, 0.88911, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6008952A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:8]))
out["fg3"] = focal_length(build(table[13:16]))
out["fg5"] = focal_length(build(table[18:27]))
print(json.dumps(out))
