"""Light field camera optics of a microscope, first example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (70.2797, 8.25, 1.48749),  # 1
    (-46.3398, 3.0129, 1.801),
    (-133.0073, 1.0398, None),
    (62.4945, 6.0, 1.801),
    (-62.6703, 1.5, 1.65412),  # 5
    (38.1588, 9.3728, None),
    (INF, 23.0, 1.51633),
    (INF, 79.13, None),
    (-29.1265, 3.0, 1.51633),
    (-37.7186, 1.0, None),  # 10
    (162.5227, 3.0, 1.6398),
    (48.6267, 6.5, 1.51633),
    (-50.9241, 170.1219, None),
    (51.3286, 2.6, 1.497),
    (215.1066, 10.0, None),  # 15
    (INF, 2.0, 1.51633),
    (INF, 10.0, None),
    (24.2804, 3.0115, 1.78472),
    (47.9341, 13.2756, None),
    (28.3335, 1.0272, 1.6398),  # 20
    (12.7677, 3.1345, None),
    (13.1581, 6.4123, 1.497),
    (-20.3492, 8.3922, 1.78472),
    (61.2789, 31.4873, None),
    (-12.121, 3.4473, 1.6398),  # 25
    (-96.9333, 13.7561, None),
    (-33.2466, 4.4938, 1.78472),
    (-25.3688, 0.6925, None),
    (9634.5724, 3.996, 1.78472),
    (-48.5903, 47.3463, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150454B2/example-1")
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
