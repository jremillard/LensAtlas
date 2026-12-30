"""Zoom lens, 14 elements, 29 to 40 mm, f/4.1 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d1, d8, d13, d18, d24, d26
    1: (3.0, 43.08, 3.15, 14.45, 1.0, 38.799594),
    2: (3.15, 26.45, 6.26, 11.36, 5.54, 38.788428),
}


def rows(d1, d8, d13, d18, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (166.155, d1, 1.7859),  # 1
        (2258.151, 0.1, None),
        (104.837, 1.4, 1.7725),
        (23.65, 8.83, None),
        (-97.358, 1.2, 1.7725),  # 5
        (50.261, 0.1, None),
        (39.716, 4.29, 1.84666),
        (312.638, d8, None),
        (46.271, 4.44, 1.618),
        (-53.701, 0.1, None),  # 10
        (29.313, 6.21, 1.62041),
        (-30.907, 1.1, 1.76182),
        (71.418, d13, None),
        (-197.515, 3.6, 1.76182),
        (-15.669, 1.0, 1.7859),  # 15
        (93.118, 0.69, None),
        (-128.841, 1.0, 1.834),
        (63.731, d18, None),
        (157.379, 5.76, 1.48749),
        (-24.479, 0.1, None),  # 20
        (48.853, 5.2, 1.51454),
        (-54.061, 1.86, None),
        (-28.001, 1.2, 1.7859),
        (-93.629, d24, None),
        (-933.686, 1.5, 1.76182),  # 25
        (240.157, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5264965A/embodiment-3")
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
