"""Zoom lens, 6 elements, 1 to 1.216 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d12
    1: (5.452, 0.05, 0.7271974),
    2: (4.956, 0.547, 0.7372668),
    3: (4.459, 1.043, 0.7547974),
}


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (13.048, 0.255, 1.589),  # 1
        (2.107, d2, None),
        (5.226, 0.454, 1.589),
        (-7.48, d4, None),
        (2.282, 0.369, 1.589),  # 5
        (31.295, 0.014, None),
        (1.412, 0.496, 1.589),
        (INF, 0.099, None),
        (-5.555, 0.638, 1.785),
        (0.755, 0.135, None),  # 10
        (3.444, 0.284, 1.691),
        (-1.376, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3942874A/example-3")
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
print(json.dumps(out))
