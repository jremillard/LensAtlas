"""Camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.709, 0.0707, 1.64328),  # 1
    (0.88, 0.2743, None),
    (2.5246, 0.1646, 1.58913),
    (-9.0518, 0.0661, None),
    (1.3704, 0.0536, 1.651),  # 5
    (0.4995, 0.2571, None),
    (1.1928, 0.0821, 1.7552),
    (3.4759, 0.0357, None),
    (3.6293, 0.6179, 1.6779),
    (-0.8696, 0.1536, None),  # 10
    (-0.885, 0.0611, 1.62004),
    (1.5573, 0.1036, None),
    (-1.4292, 0.0357, 1.80518),
    (2.0409, 0.1654, 1.7725),
    (-0.7961, 0.0036, None),  # 15
    (3.2359, 0.1361, 1.7725),
    (-2.3112, 1.3346, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3982823A/table-1")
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
