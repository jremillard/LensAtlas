"""Zoom lens for an underwater camera, 11 elements, 20.6 to 34 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d22, d24
    1: (7.2426, 32.2119, 1.0, 38.75),
    2: (18.5556, 14.6886, 7.2103, 38.75),
    3: (23.4851, 2.1326, 14.8367, 38.75),
}


def rows(d3, d11, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.0, 1.33306),  # 1
        (120.0, 12.0, 1.5168),
        (126.649, d3, None),
        (61.371, 2.0, 1.84042),
        (31.549, 13.6, None),  # 5
        (484.524, 6.4, 1.72),
        (-92.177, 0.4, None),
        (-110.435, 2.0, 1.77279),
        (32.589, 6.8, None),
        (37.334, 5.4, 1.72825),  # 10
        (88.215, d11, None),
        (42.284, 5.0, 1.744),
        (-37.228, 1.0, 1.90265),
        (-70.505, 2.2, None),
        (36.904, 6.0, 1.72825),  # 15
        (64.592, 2.1, None),
        (-30.514, 7.0, 1.86074),
        (45.292, 1.4, None),
        (-105.278, 4.2, 1.717),
        (-33.503, 0.3, None),  # 20
        (540.66, 4.2, 1.77279),
        (-34.405, d22, None),
        (INF, 1.0, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5490012A/table-2")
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
