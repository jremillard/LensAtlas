"""Scanner lens, 7 elements, 56.8 mm. Optiland 0.7.1.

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
    (26.404, 2.7, 1.48915),  # 1
    (110.46, 0.15, None),
    (18.84, 5.65, 1.59447),
    (-22.306, 1.01, 1.57392),
    (14.274, 2.4, None),  # 5
    (INF, 6.09, None),
    (-12.236, 1.01, 1.57046),
    (39.496, 5.0, 1.6052),
    (-18.927, 0.33, None),
    (-547.1, 3.5, 1.70557),  # 10
    (-21.842, 3.93, None),
    (-18.975, 2.4, 1.61669),
    (-44.946, 32.67454, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6301063B1/example-3")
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
