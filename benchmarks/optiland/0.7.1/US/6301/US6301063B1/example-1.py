"""Scanner lens, 7 elements, 56.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (41.871, 2.6, 1.48915),  # 1
    (109.44, 0.9, None),
    (21.694, 6.66, 1.57098),
    (-21.694, 1.2, 1.51678),
    (21.884, 4.8, None),  # 5
    (INF, 4.8, None),
    (-12.481, 1.21, 1.57046),
    (29.779, 6.7, 1.57098),
    (-19.434, 1.15, None),
    (116.28, 4.6, 1.70557),  # 10
    (-24.637, 4.8, None),
    (-19.075, 2.2, 1.61669),
    (-85.878, 28.95654, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6301063B1/example-1")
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
out["f_lens2"] = focal_length(build(ROWS[2:3] + [(ROWS[3][0], 0.0, None)]))
out["f_lens5"] = focal_length(build(ROWS[7:9]))
out["f_lens7"] = focal_length(build(ROWS[11:13]))
out["f_lens3"] = focal_length(build(ROWS[3:5]))
print(json.dumps(out))
