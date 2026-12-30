"""Zoom lens, 11 elements, 28.8018 to 48.5048 mm. Optiland 0.7.1.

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

POSITIONS = {  # d14, d20
    1: (8.7904, 7.4019),
    2: (6.4676, 13.5812),
    3: (3.4642, 27.037),
}


def rows(d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (28.78, 1.0, 1.7481),  # 1
        (11.27, 2.6, None),
        (13.256, 5.0, 1.54739),
        (-140.173, 2.1, None),
        (-17.493, 3.4, 1.67025),  # 5
        (-25.499, 1.0, None),
        (-143.198, 0.9, 1.77279),
        (10.344, 5.6, 1.56384),
        (-40.288, 0.1, None),
        (26.584, 4.3, 1.48749),  # 10
        (-10.323, 1.5, 1.86994),
        (-14.227, 0.55, None),
        (-120.0, 1.5, 1.49782),
        (-36.074, d14, None),
        (-31.85, 3.1, 1.6968),  # 15
        (-14.8, 1.9, None),
        (-13.005, 1.3, 1.62041),
        (-64.157, 4.5, None),
        (-13.605, 1.3, 1.62041),
        (-100.951, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5126884A/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_g1"] = focal_length(build(table[0:14]))
out["f_g2"] = focal_length(build(table[14:20]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
