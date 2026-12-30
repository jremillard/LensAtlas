"""Zoom lens, 12 elements, 71.5 to 204.999 mm, f/4.1 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (2.25, 19.898, 41.337),
    2: (22.806, 8.849, 53.103),
    3: (29.375, 0.957, 69.563),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (98.438, 3.5, 1.4645),  # 1
        (802.616, 0.1, None),
        (76.116, 2.0, 1.80458),
        (44.695, 7.3, 1.51835),
        (-279.389, d5, None),  # 5
        (-128.684, 1.2, 1.6516),
        (20.994, 3.2, 1.86074),
        (37.184, 4.1, None),
        (-37.845, 1.2, 1.6516),
        (6107.025, d10, None),  # 10
        (119.16, 4.3, 1.50137),
        (-37.088, 0.2, None),
        (71.445, 5.3, 1.5186),
        (-29.228, 1.4, 1.7552),
        (-333.136, 0.8, None),  # 15
        (22.903, 3.6, 1.54814),
        (38.213, 34.8, None),
        (-15.897, 2.1, 1.77279),
        (-24.699, 0.2, None),
        (-306.837, 2.8, 1.86074),  # 20
        (-82.419, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4840469A/embodiment-4")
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
