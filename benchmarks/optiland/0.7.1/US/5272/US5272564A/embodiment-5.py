"""Zoom lens, 14 elements, 100 to 299.698 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d24
    1: (2.794, 38.65, 20.583, 65.762986),
    2: (41.249, 19.378, 1.4, 65.765757),
    3: (54.068, 0.106, 7.854, 65.763733),
}


def rows(d8, d13, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (94.0, 3.0, 1.80454),  # 1
        (84.0, 10.0, 1.48749),
        (314396.582, 10.623, None),
        (81.0, 3.0, 1.80454),
        (53.4, 11.7, 1.49782),  # 5
        (730.69, 2.777, None),
        (11000.0, 3.5, 1.79631),
        (309.516, d8, None),
        (-550.0, 2.5, 1.65844),
        (44.5, 12.0, None),  # 10
        (-54.3, 2.5, 1.6968),
        (63.0, 3.5, 1.86074),
        (-519.766, d13, None),
        (138.0, 5.8, 1.5186),
        (-35.1, 2.8, 1.80384),  # 15
        (-60.258, d16, None),
        (54.2, 5.0, 1.49782),
        (-236.034, 8.0, None),
        (-520.0, 3.0, 1.7552),
        (263.473, 41.0, None),  # 20
        (122.5, 4.0, 1.53172),
        (-250.0, 4.3, None),
        (-37.8, 3.0, 1.51454),
        (-94.365, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272564A/embodiment-5")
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
