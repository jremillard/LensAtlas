"""Camera lens, 7 elements, 1 mm, f/1.6. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (4.6308, 0.1146, 1.60311),  # 1
    (0.8104, 0.5078, None),
    (INF, 0.4012, 1.7077),
    (-8.1556, 0.0229, None),
    (2.2008, 0.3508, 1.6779),  # 5
    (-2.2008, 0.2292, None),
    (1.0374, 0.447, 1.72),
    (-1.0374, 0.1146, 1.76182),
    (0.6774, 0.1949, None),
    (INF, 0.2292, 1.7725),  # 10
    (-1.7767, 0.0229, None),
    (1.7767, 0.2292, 1.7725),
    (INF, 0.689387, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4537476A/lens-table-1")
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
