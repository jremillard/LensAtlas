"""Zoom lens, 18 elements, 35.935 to 102.961 mm, f/3.5 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22, d30
    1: (2.0, 30.0, 3.076, 8.188, 55.233),
    2: (17.0, 15.0, 4.768, 4.824, 61.92),
    3: (29.0, 3.0, 6.827, 1.899, 67.294),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (185.306, 2.0, 1.80518),  # 1
        (73.849, 6.8, 1.62299),
        (-396.945, 0.2, None),
        (61.247, 5.3, 1.62299),
        (171.424, d5, None),  # 5
        (471.412, 1.2, 1.713),
        (23.316, 6.55, None),
        (-75.269, 2.8, 1.80518),
        (-41.887, 1.2, 1.7725),
        (146.612, 0.2, None),  # 10
        (42.007, 3.0, 1.80518),
        (81.91, d12, None),
        (94.887, 3.8, 1.62299),
        (-35.874, 1.0, 1.80518),
        (-53.215, 0.2, None),  # 15
        (29.167, 3.5, 1.62299),
        (142.742, d17, None),
        (230.823, 3.0, 1.71736),
        (-32.895, 1.2, 1.713),
        (64.352, 1.5, None),  # 20
        (-33.608, 1.0, 1.713),
        (119.484, d22, None),
        (-63.017, 5.5, 1.713),
        (-16.412, 1.0, 1.80518),
        (-26.401, 0.2, None),  # 25
        (-170.315, 1.0, 1.8061),
        (26.537, 7.5, 1.62299),
        (-54.322, 0.2, None),
        (48.635, 7.0, 1.62299),
        (159.14, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4498741A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:12]))
out["fg3"] = focal_length(build(table[12:17]))
out["fg5"] = focal_length(build(table[22:30]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
