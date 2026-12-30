"""Zoom lens, 17 elements, 36 to 102 mm, f/3.33 to 3.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d30
    1: (1.28, 19.86, 49.25495),
    2: (39.22, 1.72, 67.401108),
}


def rows(d7, d15, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (1288.781, 1.5, 1.805182),  # 1
        (116.44, 8.9, 1.51454),
        (-160.5, 0.2, None),
        (184.197, 4.0, 1.5168),
        (382.746, 0.2, None),  # 5
        (54.363, 5.0, 1.713),
        (93.059, d7, None),
        (71.277, 1.2, 1.787971),
        (21.057, 5.0, None),
        (-451.452, 4.6, 1.79631),  # 10
        (-21.196, 1.0, 1.56384),
        (65.851, 4.9, None),
        (-17.663, 1.0, 1.56732),
        (40.651, 4.8, 1.79504),
        (-62.839, d15, None),  # 15
        (50.139, 3.4, 1.620409),
        (-190.272, 0.2, None),
        (28.721, 6.1, 1.620409),
        (-530.302, 1.5, None),
        (-46.3, 1.2, 1.787971),  # 20
        (155.006, 0.2, None),
        (48.284, 4.5, 1.62004),
        (-44.812, 0.2, None),
        (-171.425, 1.3, 1.805182),
        (24.761, 3.0, None),  # 25
        (164.062, 4.1, 1.5168),
        (-45.5, 0.2, None),
        (55.542, 8.6, 1.548139),
        (-19.714, 1.3, 1.79631),
        (-71.489, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5654826A/embodiment-3")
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
