"""Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d31, d37
    1: (1.81805, 10.60697, 15.16379, 0.499931),
    2: (12.56575, 5.9402, 19.43504, 0.499798),
    3: (16.54552, 1.07619, 28.76907, 0.499526),
}


def rows(d5, d12, d31, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (104.9987, 2.5, 1.5168),  # 1
        (-98.0161, 0.1, None),
        (28.5522, 1.1, 1.7847),
        (19.4068, 4.4, 1.49782),
        (389.587, d5, None),  # 5
        (223.4423, 1.0, 1.741),
        (22.0105, 1.1, None),
        (-51.8131, 1.0, 1.741),
        (11.7594, 2.2, 1.84666),
        (122.2362, 1.2, None),  # 10
        (-16.791, 1.0, 1.741),
        (-1136.5791, d12, None),
        (INF, 1.4, None),
        (73.3665, 2.0, 1.5168),
        (-27.239, 3.61101, None),  # 15
        (29.6447, 3.3, 1.49782),
        (-14.4744, 1.0, 1.801),
        (-61.3016, 0.1, None),
        (13.315, 2.9, 1.51742),
        (-157.6315, 1.9, None),  # 20
        (390.7053, 1.0, 1.84666),
        (27.4326, 2.0, 1.48749),
        (-78.1115, 2.7773, None),
        (106.3359, 2.0, 1.80518),
        (-15.0924, 0.4904, 1.8044),  # 25
        (15.0529, 1.4, None),
        (INF, 1.4924, None),
        (22.199, 2.1, 1.64769),
        (-26.2091, 1.1, None),
        (-9.6432, 1.0, 1.795),  # 30
        (-22.0307, d31, None),
        (INF, 0.5, 1.5168),
        (INF, 4.6, None),
        (INF, 1.87, 1.5168),
        (INF, 0.3, None),  # 35
        (INF, 0.7, 1.5168),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146386B2/example-1")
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
