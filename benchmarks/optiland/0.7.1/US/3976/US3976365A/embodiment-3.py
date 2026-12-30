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
    (2.1566, 0.1859, 1.72),  # 1
    (5.5649, 0.006, None),
    (1.1925, 0.0697, 1.72),
    (0.5291, 0.231, None),
    (2.6413, 0.0651, 1.757),  # 5
    (0.6309, 0.0976, None),
    (3.945, 0.3837, 1.61659),
    (-11.256, 0.0046, None),
    (1.0887, 0.0651, 1.67),
    (0.6404, 0.4359, 1.5934),  # 10
    (-1.7832, 0.1041, None),
    (-12.1151, 0.2012, 1.757),
    (-0.8601, 0.0697, 1.80518),
    (1.844, 0.1104, None),
    (-3.1194, 0.1301, 1.6968),  # 15
    (-0.9239, 0.0093, None),
    (8.9834, 0.1394, 1.6968),
    (-1.7999, 1.7557, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976365A/embodiment-3")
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
