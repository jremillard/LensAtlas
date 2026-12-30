"""Zoom lens, 14 elements, 100 to 299.4 mm. Optiland 0.7.1.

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

POSITIONS = {  # d7, d13, d16, d26
    1: (2.79132, 41.4728, 21.8264, 56.511428),
    2: (55.3838, 2.2453, 8.4614, 56.511444),
}


def rows(d7, d13, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (108.2, 8.8, 1.49782),  # 1
        (-4776.2252, 15.8929, None),
        (84.9, 3.2, 1.79631),
        (55.8, 12.4, 1.49782),
        (832.6739, 2.5971, None),  # 5
        (3300.0, 3.3, 1.749501),
        (280.6838, d7, None),
        (-515.0, 3.5, 1.74),
        (-73.85, 2.0, 1.772789),
        (59.0, 6.0, None),  # 10
        (-63.0, 2.0, 1.713),
        (58.6, 3.5, 1.804581),
        (-3068.9296, d13, None),
        (131.5, 6.0, 1.531721),
        (-36.4, 2.0, 1.804581),  # 15
        (-64.5181, d16, None),
        (INF, 1.0, None),
        (45.42, 5.5, 1.49782),
        (-103.422, 6.2, None),
        (-83.95, 3.0, 1.68893),  # 20
        (-3732.2486, 5.0, None),
        (INF, 37.0, None),
        (195.0, 3.5, 1.71736),
        (-141.2622, 3.0, None),
        (-35.15, 3.0, 1.651599),  # 25
        (-110.5743, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579171A/embodiment-1")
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
