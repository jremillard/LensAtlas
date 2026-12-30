"""Zoom lens, 16 elements, 82.4 to 388.4 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18, d20, d25, d28
    1: (4.13, 20.88, 11.25, 50.33, 27.63, 41.009724),
    2: (45.96, 11.96, 20.17, 36.67, 17.32, 64.96358),
    3: (66.11, 2.1, 30.03, 40.91, 3.81, 74.231404),
}


def rows(d5, d12, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (239.8352, 3.6, 1.79504),  # 1
        (115.2026, 9.5, 1.49782),
        (-252.5673, 0.2, None),
        (84.0283, 7.7, 1.49782),
        (371.7031, d5, None),  # 5
        (-266.4667, 1.8, 1.83481),
        (72.9431, 4.0, None),
        (-335.3573, 1.7, 1.72916),
        (37.6276, 5.0, 1.7847),
        (-314.5027, 5.2, None),  # 10
        (-64.3696, 2.0, 1.734),
        (302.4627, d12, None),
        (77.3663, 5.5, 1.60311),
        (-205.5291, 0.2, None),
        (174.276, 5.2, 1.49782),  # 15
        (-54.2264, 2.0, 1.80809),
        (-77.9537, 1.6, None),
        (INF, d18, None),
        (-40.0175, 2.5, 1.48749),
        (-66.2219, d20, None),  # 20
        (161.3373, 2.9, 1.48749),
        (-94.9495, 0.2, None),
        (57.8327, 5.1, 1.48749),
        (-51.4556, 1.5, 1.80518),
        (-132.5543, d25, None),  # 25
        (-136.8248, 4.0, 1.80518),
        (-28.2489, 1.4, 1.795),
        (60.3266, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8081390B2/example-6")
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
