"""Zoom lens, 11 elements, 29.003 to 84.937 mm, f/3.85 to 11.3. Optiland 0.7.1.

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
    1: (8.081, 8.524176),
    2: (2.5, 54.131736),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-25.483, 1.56, 1.80518),  # 1
        (-33.488, 0.47, None),
        (-82.617, 3.5, 1.63854),
        (-25.355, 1.93, None),
        (-16.42, 5.0, 1.8155),  # 5
        (9.975, 3.74, 1.71736),
        (-44.864, 0.12, None),
        (15.96, 2.5, 1.51823),
        (-10.749, 3.6, 1.834),
        (-14.81, 0.1, None),  # 10
        (53.692, 2.33, 1.48749),
        (-10.695, 4.88, 1.84666),
        (-24.797, d13, None),
        (-91.312, 2.25, 1.72825),
        (-14.627, 1.14, None),  # 15
        (-14.464, 1.1, 1.7725),
        (105.326, 3.75, None),
        (-9.121, 0.63, 1.757),
        (-26.268, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5526187A/embodiment-1")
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
