"""Zoom lens, 11 elements, 28.998 to 86.868 mm, f/3.7 to 10.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14, d20
    1: (2.4, 7.85, 8.497303),
    2: (8.69, 1.56, 53.483167),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-27.696, 1.8, 1.80518),  # 1
        (-42.929, 0.1, None),
        (-196.461, 2.22, 1.63854),
        (-30.051, d4, None),
        (-18.799, 0.85, 1.834),  # 5
        (8.349, 4.55, 1.72825),
        (-44.166, 0.1, None),
        (20.127, 5.39, 1.51823),
        (-9.729, 6.0, 1.834),
        (-14.594, 0.1, None),  # 10
        (43.443, 2.5, 1.5168),
        (-13.099, 0.8, 1.84666),
        (-29.593, 1.2, None),
        (INF, d14, None),
        (94.437, 2.94, 1.72825),  # 15
        (-16.503, 0.1, None),
        (-22.748, 1.0, 1.7725),
        (32.976, 4.36, None),
        (-9.169, 1.2, 1.757),
        (-37.885, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724192A/embodiment-3")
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
