"""Camera lens, 10 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.1413, 0.186, 1.72),  # 1
    (5.5682, 0.006, None),
    (1.2587, 0.0698, 1.72),
    (0.5311, 0.232, None),
    (2.4881, 0.0651, 1.757),  # 5
    (0.6393, 0.0977, None),
    (4.2587, 0.3636, 1.61659),
    (-7.5941, 0.0047, None),
    (1.0986, 0.0651, 1.67),
    (0.6588, 0.4655, 1.5927),  # 10
    (-1.6073, 0.1042, None),
    (-6.3013, 0.1753, 1.757),
    (-0.8649, 0.0698, 1.80518),
    (1.84, 0.1046, None),
    (-3.0518, 0.1395, 1.6968),  # 15
    (-0.957, 0.0093, None),
    (11.4357, 0.1395, 1.6968),
    (-1.5778, 1.7557, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976365A/embodiment-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
