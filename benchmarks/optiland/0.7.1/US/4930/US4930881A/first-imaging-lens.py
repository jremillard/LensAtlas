"""Camera lens, 5 elements, 67.6 mm, f/6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (10.1957, 2.6094, 1.6968),  # 1
    (20.234, 1.956, None),
    (-60.1027, 0.8004, 1.68893),
    (10.6998, 1.2738, None),
    (20.1357, 1.8096, 1.744),  # 5
    (-30.9758, 1.215, None),
    (INF, 1.32, None),
    (-118.2237, 2.0871, 1.5927),
    (-11.0779, 0.5827, None),
    (-10.5142, 0.8024, 1.788),  # 10
    (-119.2017, 46.7424, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4930881A/first-imaging-lens")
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
print(json.dumps(out))
