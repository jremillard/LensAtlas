"""Zoom projection lens, 14 elements, 106 to 214 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 10000.0  # of the object

POSITIONS = {  # d6, d11, d13, d18, d28
    1: (4.42, 30.55, 6.47, 120.0, 39.14),
    2: (38.45, 2.1, 0.89, 120.0, 39.14),
}


def rows(d6, d11, d13, d18, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (105.937, 4.0, 1.7618),  # 1
        (70.583, 3.5, None),
        (72.245, 16.0, 1.4875),
        (802.877, 0.2, None),
        (140.798, 9.0, 1.5891),  # 5
        (-1101.478, d6, None),
        (-330.513, 2.0, 1.713),
        (62.94, 30.0, None),
        (-159.981, 1.8, 1.5891),
        (54.786, 8.0, 1.8052),  # 10
        (197.638, d11, None),
        (-147.943, 2.0, 1.5168),
        (355.584, d13, None),
        (405.215, 4.7, 1.62),
        (-76.981, 0.2, None),  # 15
        (45.557, 7.0, 1.5407),
        (-136.173, 3.2, 1.8061),
        (51.08, d18, None),
        (-416.624, 14.0, 1.4565),
        (-102.409, 0.2, None),  # 20
        (1197.039, 13.0, 1.4565),
        (-183.474, 0.3, None),
        (243.412, 16.5, 1.4565),
        (-225.276, 4.0, 1.7618),
        (-2408.505, 10.0, None),  # 25
        (INF, 110.0, 1.5168),
        (INF, 185.0, 1.5152),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5764419A/embodiment-3")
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
