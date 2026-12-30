"""Zoom copying lens, 190 to 200 mm F/8, magnification 0.64 to 1.414. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d13
    1: (1.914, 11.884, 11.884, 1.914, 437.998),
    2: (0.584, 12.549, 12.549, 0.584, 370.165),
    3: (2.796, 11.443, 11.443, 2.796, 281.49),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-244.38, 2.56, 1.6129),  # 1
        (197.07, d2, None),
        (51.53, 7.17, 1.6779),
        (572.49, 2.54, None),
        (33.47, 5.16, 1.6545),  # 5
        (25.89, d6, None),
        (INF, d7, None),
        (-25.89, 5.16, 1.6545),
        (-33.47, 2.54, None),
        (-572.49, 7.17, 1.6779),  # 10
        (-51.53, d11, None),
        (-197.07, 2.56, 1.6129),
        (244.38, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5278697A/embodiment-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_first"] = focal_length(build(table[0:2]))
out["f_front"] = focal_length(build(table[2:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
