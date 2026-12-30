"""Zoom lens, 17 elements, 81.6 to 392 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d26, d29
    1: (2.55, 63.17, 3.8, 44.06, 5.18, 59.54493),
    2: (34.06, 25.94, 9.51, 24.44, 10.39, 73.969297),
    3: (52.41, 2.0, 15.1, 18.61, 2.0, 88.173252),
}


def rows(d5, d13, d18, d21, d26, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (171.6481, 2.5, 1.801),  # 1
        (76.0506, 10.0, 1.49782),
        (-1159.1033, 0.2, None),
        (75.7456, 9.4, 1.49782),
        (-4872.1548, d5, None),  # 5
        (-328.725, 1.8, 1.7725),
        (73.4374, 6.1, 1.78472),
        (-147.7219, 2.5, None),
        (-443.0291, 3.0, 1.72825),
        (-136.4061, 1.7, 1.62299),  # 10
        (58.1952, 6.7, None),
        (-51.5189, 2.0, 1.7725),
        (241.1192, d13, None),
        (68.8807, 6.0, 1.60311),
        (-72.6635, 0.2, None),  # 15
        (99.8244, 5.5, 1.5168),
        (-79.149, 2.0, 1.84666),
        (-829.9328, d18, None),
        (-55.7432, 2.0, 1.48749),
        (-144.4046, 2.0, None),  # 20
        (INF, d21, None),
        (109.936, 6.0, 1.48749),
        (-33.438, 1.2, 1.834),
        (-70.6173, 0.1, None),
        (52.7594, 4.0, 1.48749),  # 25
        (403.479, d26, None),
        (255.8792, 3.7, 1.7552),
        (-35.1477, 1.1, 1.7725),
        (37.3687, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8339712B2/example-3")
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
