"""Projection lens, 13 elements, 1 to 1.4503 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13, d16, d18, d27
    1: (0.48683, 0.39954, 0.05073, 0.23701, 0.0005860707),
    2: (0.27472, 0.31086, 0.23602, 0.35252, 0.0006150715),
    3: (0.07963, 0.20041, 0.48808, 0.406, 0.0007986127),
}


def rows(d8, d13, d16, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (1.1923, 0.20745, 1.5168),  # 1
        (40.7319, 0.00591, None),
        (5.127, 0.08075, 1.59551),
        (0.6505, 0.20053, None),
        (-3.1903, 0.05121, 1.497),  # 5
        (0.802, 0.13825, None),
        (0.9387, 0.07949, 1.84666),
        (1.5018, d8, None),
        (10.4141, 0.07732, 1.7433),
        (-2.3939, 0.00589, None),  # 10
        (1.6036, 0.07285, 1.713),
        (22.0389, 0.2068, None),
        (INF, d13, None),
        (-3.1039, 0.09933, 1.70154),
        (-0.529, 0.04727, 1.84666),  # 15
        (-1.1107, d16, None),
        (1.2369, 0.0453, 1.80518),
        (0.7618, d18, None),
        (-0.4948, 0.05121, 1.78472),
        (-9.2568, 0.21183, 1.713),  # 20
        (-0.6645, 0.00591, None),
        (8.842, 0.10399, 1.62041),
        (-2.8682, 0.00591, None),
        (4.2141, 0.13326, 1.84666),
        (-2.6357, 0.48672, None),  # 25
        (INF, 0.93276, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6008952A/embodiment-2")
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
out["fg2"] = focal_length(build(table[8:12]))
out["fg3"] = focal_length(build(table[13:16]))
out["fg5"] = focal_length(build(table[18:27]))
print(json.dumps(out))
