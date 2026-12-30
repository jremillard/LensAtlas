"""Camera lens, 19 elements, 123.5 mm, f/1.6 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.48  # no value depends on it

POSITIONS = {  # d8, d15, d18, d34
    1: (0.77634, 52.58988, 4.01614, 22.934132),
    2: (34.38666, 13.78311, 9.21258, 22.934123),
    3: (50.62356, 2.74391, 4.01488, 22.934157),
}


def rows(d8, d15, d18, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (1502.13023, 2.3, 1.80518),  # 1
        (90.78012, 5.8, None),
        (1926.73228, 4.3, 1.49782),
        (-183.73229, 0.2, None),
        (109.90946, 7.6, 1.60311),  # 5
        (-255.50723, 0.2, None),
        (58.97339, 9.0, 1.60311),
        (888.25417, d8, None),
        (52.54722, 1.0, 1.77279),
        (16.69305, 4.4, None),  # 10
        (-94.40983, 1.3, 1.77279),
        (270.28738, 3.3, None),
        (-18.84218, 1.0, 1.713),
        (29.89061, 3.7, 1.80518),
        (-54.55838, d15, None),  # 15
        (-27.12786, 1.0, 1.77279),
        (48.81202, 3.5, 1.7847),
        (-182.34763, d18, None),
        (-84.05917, 4.4, 1.5168),
        (-28.13976, 0.2, None),  # 20
        (191.32051, 11.0, 1.49782),
        (-23.89707, 1.0, 1.7495),
        (-60.76258, 0.2, None),
        (94.96796, 5.5, 1.48749),
        (-80.33178, 0.2, None),  # 25
        (36.35731, 6.5, 1.48749),
        (647.60464, 25.4564, None),
        (-4355.69598, 1.2, 1.75692),
        (20.13725, 5.01602, None),
        (23.41871, 6.0, 1.50137),  # 30
        (-39.05657, 0.2, None),
        (44.0663, 5.8, 1.50137),
        (-20.99092, 1.0, 1.79631),
        (-92.42991, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4591244A/embodiment-4")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
