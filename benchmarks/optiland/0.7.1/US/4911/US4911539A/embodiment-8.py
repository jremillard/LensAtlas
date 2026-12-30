"""Zoom lens, 10 elements, 36.041 to 78.01 mm, f/3.6 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (10.3936, 10.044268),
    2: (4.9236, 27.929181),
    3: (1.5336, 51.92174),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (20.13, 2.95, 1.53172),  # 1
        (52.627, 1.1, None),
        (-28.096, 1.5, 1.80411),
        (62.451, 1.4, None),
        (-15.133, 2.0, 1.62588),  # 5
        (-22.829, 0.2, None),
        (65.465, 3.0, 1.7495),
        (-31.478, 0.2, None),
        (44.037, 4.0, 1.51823),
        (-10.414, 1.0, 1.86074),  # 10
        (-18.039, 2.43, None),
        (-74.663, 1.2, 1.7552),
        (-41.22, d13, None),
        (-36.421, 2.7, 1.80458),
        (-14.559, 1.66, None),  # 15
        (-12.447, 1.2, 1.834),
        (-46.535, 2.1, None),
        (-17.231, 1.3, 1.834),
        (-42.651, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-8")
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
