"""Zoom lens, 12 elements, 32.5 to 44 mm, f/2.5 to 2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d11, d14, d19, d27
    1: (4.0, 0.5, 12.5, 4.5, 9.0, 0.574),
    2: (6.66, 2.44, 7.159, 9.441, 4.8, 0.574),
    3: (9.388, 4.312, 3.133, 12.867, 0.8, 0.574),
}


def rows(d6, d9, d11, d14, d19, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (168.556, 4.7, 1.713),  # 1
        (-168.556, 0.2, None),
        (81.445, 2.0, 1.58913),
        (27.995, 15.2, None),
        (-29.718, 1.6, 1.58913),  # 5
        (153.249, d6, None),
        (-322.127, 6.0, 1.7725),
        (-25.133, 1.6, 1.71736),
        (-46.129, d9, None),
        (42.357, 4.8, 1.7725),  # 10
        (-225.222, d11, None),
        (INF, 8.0, None),
        (-43.916, 1.5, 1.48749),
        (43.916, d14, None),
        (-1155.095, 6.0, 1.618),  # 15
        (-45.884, 1.6, 1.80518),
        (104.016, 3.0, None),
        (784.394, 7.2, 1.4931),
        (-34.259, d19, None),
        (93.617, 5.0, 1.5168),  # 20
        (-93.617, 0.3, None),
        (45.495, 4.6, 1.713),
        (117.54, 12.9, None),
        (INF, 25.0, 1.5168),
        (INF, 4.2, None),  # 25
        (INF, 2.75, 1.50847),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785055B2/example-7")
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
