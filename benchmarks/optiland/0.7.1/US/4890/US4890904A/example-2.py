"""Zoom lens, 16 elements, 36.1 to 204 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19, d30
    1: (1.1, 24.223, 12.702, 42.355324),
    2: (33.519, 3.007, 1.5, 87.962627),
}


def rows(d6, d13, d19, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (239.056, 2.4, 1.80518),  # 1
        (60.943, 1.986, None),
        (87.799, 6.9, 1.62041),
        (-446.232, 0.1, None),
        (52.263, 7.5, 1.6968),  # 5
        (-1539.288, d6, None),
        (253.696, 1.5, 1.83481),
        (24.231, 7.132, None),
        (-72.365, 1.5, 1.6968),
        (22.39, 5.8, 1.84666),  # 10
        (-204.482, 1.771, None),
        (-39.111, 1.5, 1.7725),
        (INF, d13, None),
        (-14786.242, 3.9, 1.48749),
        (-46.931, 0.1, None),  # 15
        (33.73, 6.9, 1.48749),
        (-74.418, 1.251, None),
        (-43.973, 1.5, 1.834),
        (-1350.44, d19, None),
        (24.989, 7.5, 1.56873),  # 20
        (-1805.014, 0.5, None),
        (731.881, 1.5, 1.80518),
        (81.179, 4.267, None),
        (79.302, 1.5, 1.834),
        (19.901, 7.3, 1.54814),  # 25
        (-98.365, 0.4, None),
        (56.519, 3.468, 1.58144),
        (-5453.894, 8.743, None),
        (-17.153, 1.7, 1.7725),
        (-27.052, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4890904A/example-2")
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
