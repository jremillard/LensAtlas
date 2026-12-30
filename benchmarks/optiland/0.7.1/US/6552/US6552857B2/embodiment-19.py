"""Zoom lens, 8 elements, 85 to 80.66 mm, f/2.9 to 3. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d15, d17
    1: (9.57, 13.49, 2.04, 39.009636),
    2: (9.57, 1.0, 3.64, 49.886475),
    3: (1.05, 15.98, 2.04, 39.010531),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (43.529, 5.74, 1.618),  # 1
        (1329.322, 0.1, None),
        (57.773, 3.48, 1.618),
        (146.924, 4.07, None),
        (-152.867, 1.4, 1.7293),  # 5
        (69.999, d6, None),
        (INF, 2.16, None),
        (-78.639, 1.03, 1.517),
        (34.758, 3.12, None),
        (-61.613, 3.83, 1.7725),  # 10
        (-43.623, 0.1, None),
        (43.469, 6.04, 1.5924),
        (-65.513, d13, None),
        (-123.985, 4.93, 1.7725),
        (-31.37, d15, None),  # 15
        (-27.441, 1.17, 1.66672),
        (804.045, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-19")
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
