"""Zoom lens, 6 elements, 36.001 to 68 mm, f/4.1 to 7.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (11.5569, 9.591803),
    2: (6.3876, 23.605083),
    3: (2.8688, 41.623356),
}


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (14.139, 2.5, 1.5186),  # 1
        (25.439, 2.5, None),
        (-17.871, 4.5, 1.80384),
        (21.446, 0.4, None),
        (26.319, 4.0, 1.53172),  # 5
        (-14.601, 0.5, None),
        (20.589, 4.5, 1.54814),
        (-56.295, d8, None),
        (-17.775, 1.9, 1.78472),
        (-14.986, 5.8, None),  # 10
        (-12.81, 1.3, 1.90265),
        (-46.351, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929069A/table-2")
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
