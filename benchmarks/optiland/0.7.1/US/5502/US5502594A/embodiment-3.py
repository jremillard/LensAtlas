"""Zoom lens, 13 elements, 76.499 to 292 mm, f/4.62 to 5.77. Optiland 0.7.1.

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

POSITIONS = {  # d5, d8, d11, d17, d20
    1: (2.0535, 4.1341, 55.3562, 30.1656, 41.51727),
    2: (25.9285, 20.1309, 23.7336, 21.9163, 65.39144),
    3: (61.43, 20.1276, 9.2402, 0.9115, 100.8907),
}


def rows(d5, d8, d11, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (280.061, 2.0, 1.79631),  # 1
        (77.586, 7.3, 1.49782),
        (-428.027, 0.2, None),
        (87.627, 6.5, 1.5186),
        (-427.957, d5, None),  # 5
        (-142.978, 1.7, 1.54814),
        (22.745, 5.5, 1.62004),
        (104.648, d8, None),
        (-52.404, 1.5, 1.78797),
        (56.961, 3.6, 1.64831),  # 10
        (-75.627, d11, None),
        (152.933, 3.8, 1.717),
        (-43.246, 1.6, 1.86074),
        (-83.641, 0.5, None),
        (71.466, 4.5, 1.6228),  # 15
        (-42.561, 1.6, 1.80384),
        (-150.924, d17, None),
        (156.427, 3.7, 1.80384),
        (-36.315, 1.5, 1.77279),
        (33.124, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5502594A/embodiment-3")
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
