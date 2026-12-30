"""Projection lens, 10 elements, 1 mm, f/2. Optiland 0.7.1.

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
    (1.2563, 0.0496, 1.5814),  # 1
    (0.4463, 0.1824, 1.497),
    (12.0837, 0.0017, None),
    (0.4186, 0.1333, 1.595),
    (2.3358, 0.2248, None),  # 5
    (-2.7687, 0.0221, 1.5371),
    (0.2274, 0.0647, None),
    (0.306, 0.0441, 1.7598),
    (5.2947, 0.022, None),
    (2.1129, 0.0193, 1.7144),  # 10
    (0.3018, 0.1212, None),
    (-0.2292, 0.0248, 1.718),
    (0.4935, 0.0896, 1.6204),
    (-0.4081, 0.0437, None),
    (3.5109, 0.0976, 1.6663),  # 15
    (-0.4402, 0.0017, None),
    (0.6401, 0.0702, 1.6798),
    (26.5577, 0.1299, None),
    (INF, 0.3583, 1.5163),
    (INF, 6.28805e-05, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6038078A/table-4")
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
out["F2"] = focal_length(build(ROWS[5:11]))
out["F3"] = focal_length(build(ROWS[11:18]))
out["F2S"] = focal_length(build(ROWS[9:11]))
print(json.dumps(out))
