"""Zoom lens, 12 elements, 71.5 to 205 mm, f/4.1 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.825, 15.816, 55.65),
    2: (24.32, 9.559, 63.19),
    3: (38.65, 0.452, 83.289),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (153.844, 2.3, 1.80458),  # 1
        (71.737, 5.8, 1.5168),
        (-449.461, 0.1, None),
        (107.481, 4.6, 1.5168),
        (-278.364, d5, None),  # 5
        (-207.164, 1.2, 1.6935),
        (20.395, 4.0, 1.86074),
        (40.805, 4.0, None),
        (-32.559, 1.2, 1.6935),
        (-687.887, d10, None),  # 10
        (104.039, 4.2, 1.49782),
        (-38.434, 0.2, None),
        (52.401, 5.5, 1.48749),
        (-31.88, 1.4, 1.74),
        (-126.223, 0.8, None),  # 15
        (32.945, 4.6, 1.62041),
        (182.768, 13.1, None),
        (-181.312, 1.6, 1.76684),
        (24.638, 9.8, None),
        (113.747, 3.2, 1.62588),  # 20
        (-66.352, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4840469A/embodiment-6")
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
