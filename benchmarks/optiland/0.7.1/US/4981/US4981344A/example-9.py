"""Symmetric wide-angle copying lens, 140 mm F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-352.103, 3.2, 1.59551),  # 1
    (130.436, 1.9, None),
    (29.936, 6.4, 1.77551),
    (43.583, 3.6, 1.683),
    (24.458, 1.3, None),  # 5
    (45.773, 2.1, 1.72),
    (208.016, 4.0, None),
    (INF, 4.0, None),
    (-208.016, 2.1, 1.72),
    (-45.773, 1.3, None),  # 10
    (-24.458, 3.6, 1.683),
    (-43.583, 6.4, 1.77551),
    (-29.936, 1.9, None),
    (-130.436, 3.2, 1.59551),
    (352.103, 262.222, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
