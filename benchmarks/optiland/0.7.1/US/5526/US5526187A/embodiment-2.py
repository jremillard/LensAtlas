"""Zoom lens, 10 elements, 28.997 to 74.972 mm, f/3.85 to 9.54. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (7.907, 8.001805),
    2: (2.53, 46.058273),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-23.817, 5.0, 1.755),  # 1
        (-33.186, 0.1, None),
        (308.62, 3.5, 1.63854),
        (-29.471, 3.0, None),
        (-20.063, 4.0, 1.835),  # 5
        (8.449, 3.0, 1.62374),
        (-40.387, 0.1, None),
        (19.836, 5.0, 1.51823),
        (-10.334, 5.0, 1.834),
        (-18.137, 0.1, None),  # 10
        (142.047, 2.4, 1.48749),
        (-19.752, d12, None),
        (-24.551, 1.6, 1.72825),
        (-16.228, 2.96, None),
        (-18.734, 1.3, 1.7725),  # 15
        (-62.166, 5.0, None),
        (-10.881, 1.0, 1.757),
        (-52.497, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5526187A/embodiment-2")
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
