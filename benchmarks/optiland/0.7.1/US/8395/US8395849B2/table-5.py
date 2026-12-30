"""Camera lens, 10 elements, 39.14 mm, f/3.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16
    1: (INF, 12.0835, 3.7111),
    2: (75.086, 12.3858, 18.5251),
    3: (34.477, 13.6139, 33.035),
}


def rows(d10, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (54.2302, 2.0, 1.48749),  # 1
        (17.3305, 2.64, None),
        (49.6086, 1.0, 1.48749),
        (14.4559, 2.12, None),
        (31.2482, 3.0, 1.762),  # 5
        (-79.9498, 6.16, None),
        (27.4214, 4.0, 1.61272),
        (-23.9284, 0.1, None),
        (-65.2739, 2.0, 1.61293),
        (14.0969, d10, None),  # 10
        (INF, 4.0, None),
        (-48.3211, 1.2, 1.62588),
        (39.1123, 4.0, 1.618),
        (-19.8696, 0.1, None),
        (71.4649, 3.45, 1.61881),  # 15
        (-484.0506, d16, None),
        (-212.3723, 1.2, 1.54814),
        (38.9548, 1.55, None),
        (-304.0438, 2.55, 1.744),
        (-46.298, 41.082648, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8395849B2/table-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
