"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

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
    (INF, 0.6238, 1.883),  # 1
    (1.3366, 0.5758, None),
    (INF, 0.093, None),
    (-15.4125, 0.452, 1.883),
    (3.0857, 0.2676, None),  # 5
    (4.6793, 1.0834, 1.69895),
    (-2.6759, 0.5759, None),
    (-21.7597, 0.3899, 1.883),
    (-28.0944, 0.2651, None),
    (INF, 1.1697, None),  # 10
    (INF, 0.739, 1.6968),
    (-3.1521, 0.0312, None),
    (INF, 0.0468, None),
    (4.278, 1.2638, 1.6516),
    (-1.9266, 0.4679, 1.92286),  # 15
    (-5.2633, 0.078, None),
    (INF, 0.0468, None),
    (INF, 0.9357, 1.518),
    (INF, 0.6263, None),
    (INF, 0.7798, 1.51633),  # 20
    (INF, 0.0156, 1.513),
    (INF, 0.7798, 1.506),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9182585B2/lens-table-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
