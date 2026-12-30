"""Telephoto lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (60.1219, 7.9999, 1.497),  # 1
    (-158.9389, 0.1996, None),
    (45.6746, 6.3984, 1.497),
    (170.9999, 2.1976, None),
    (-246.007, 3.2008, 1.63636),  # 5
    (48.573, 14.0001, None),
    (36.0737, 4.8006, 1.7725),
    (79.1667, 2.8003, None),
    (25.9565, 2.0, 1.54072),
    (18.5907, 6.4, None),  # 10
    (252.3552, 3.2, 1.62588),
    (-45.66, 1.6, 1.58913),
    (33.7926, 13.1999, None),
    (93.274, 3.1983, 1.734),
    (-43.1743, 1.2006, None),  # 15
    (-45.7817, 1.2, 1.58144),
    (27.9911, 2.8, 1.58913),
    (1418.8106, 31.39873, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4527868A/embodiment-3-table-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
out["f_g1"] = focal_length(build(ROWS[0:6]))
out["f_g2"] = focal_length(build(ROWS[6:13]))
out["f_g3"] = focal_length(build(ROWS[13:18]))
print(json.dumps(out))
