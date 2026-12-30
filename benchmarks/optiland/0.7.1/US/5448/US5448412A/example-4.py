"""Zoom lens, 15 elements, 100 to 400 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d9, d14, d17, d25
    1: (2.23, 50.85, 19.51, 74.827379),
    2: (47.88, 3.05, 21.66, 74.856035),
}


def rows(d9, d14, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (129.622, 6.8, 1.48749),  # 1
        (485.042, 0.8, None),
        (59.601, 9.1, 1.48749),
        (117.513, 2.3, None),
        (68.058, 3.8, 1.8061),  # 5
        (48.222, 20.07, None),
        (89.413, 10.2, 1.48749),
        (-135.866, 3.3, 1.68893),
        (-473.446, d9, None),
        (-367.978, 1.8, 1.7725),  # 10
        (49.672, 3.8, None),
        (-56.654, 2.0, 1.755),
        (34.364, 4.3, 1.84666),
        (317.867, d14, None),
        (105.947, 5.8, 1.48749),  # 15
        (-35.577, 2.2, 1.8061),
        (-58.808, d17, None),
        (44.742, 4.7, 1.48749),
        (-231.236, 2.2, 1.76182),
        (672.066, 46.08, None),  # 20
        (71.116, 3.3, 1.56732),
        (-452.605, 2.86, None),
        (-40.754, 1.9, 1.7725),
        (51.699, 4.9, 1.57309),
        (-74.09, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448412A/example-4")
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
