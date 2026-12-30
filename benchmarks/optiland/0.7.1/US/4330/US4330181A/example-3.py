"""Zoom lens, 15 elements, 52.01 to 194 mm, f/2.9 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d27
    1: (1.77, 27.44, 36.915392),
    2: (9.06, 20.14, 44.284068),
    3: (21.36, 7.84, 66.282109),
    4: (27.68, 1.52, 87.4186),
}


def rows(d6, d13, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (106.463, 5.73, 1.48749),  # 1
        (232.301, 0.1, None),
        (125.51, 1.6, 1.64769),
        (43.622, 1.61, None),
        (43.955, 10.52, 1.48749),  # 5
        (-128.26, d6, None),
        (-151.637, 1.4, 1.64),
        (20.251, 9.64, 1.64769),
        (-57.769, 0.1, None),
        (-82.471, 1.3, 1.7725),  # 10
        (65.005, 4.4, None),
        (-28.276, 1.3, 1.6172),
        (-94.64, d13, None),
        (181.414, 1.2, 1.7618),
        (30.521, 6.2, 1.64),  # 15
        (-81.897, 0.14, None),
        (25.123, 7.98, 1.64),
        (111.479, 0.1, None),
        (23.363, 8.41, 1.48749),
        (-69.85, 3.43, 1.816),  # 20
        (19.018, 2.15, None),
        (38.478, 5.35, 1.71736),
        (-62.2, 0.27, None),
        (-59.154, 6.61, 1.816),
        (-27.907, 2.15, None),  # 25
        (-18.89, 1.2, 1.883),
        (-100.511, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4330181A/example-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
