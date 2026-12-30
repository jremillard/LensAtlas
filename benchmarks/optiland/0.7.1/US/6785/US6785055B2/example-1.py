"""Zoom lens, 12 elements, 32.5 to 43.976 mm, f/3 to 2.89. Optiland 0.7.1.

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
    1: (3.99, 0.7, 11.3, 5.5, 9.2, 0.52),
    2: (6.053, 2.747, 7.19, 9.61, 5.09, 0.52),
    3: (9.148, 4.128, 2.714, 14.086, 0.614, 0.52),
}


def rows(d6, d9, d11, d14, d19, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (157.44, 4.7, 1.62041),  # 1
        (-157.44, 0.2, None),
        (98.548, 2.0, 1.62041),
        (27.738, 15.3, None),
        (-27.075, 1.6, 1.5168),  # 5
        (132.895, d6, None),
        (INF, 6.0, 1.7725),
        (-25.51, 1.6, 1.7552),
        (-45.607, d9, None),
        (44.493, 4.6, 1.7725),  # 10
        (-161.152, d11, None),
        (INF, 9.2, None),
        (-40.663, 1.5, 1.48749),
        (40.663, d14, None),
        (323.724, 4.5, 1.618),  # 15
        (-52.163, 1.6, 1.80518),
        (96.651, 3.0, None),
        (INF, 7.0, 1.4931),
        (-34.312, d19, None),
        (103.351, 5.3, 1.5168),  # 20
        (-103.351, 0.3, None),
        (46.574, 4.5, 1.58913),
        (206.718, 11.16, None),
        (INF, 25.0, 1.5168),
        (INF, 5.0, None),  # 25
        (INF, 3.0, 1.50847),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785055B2/example-1")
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
