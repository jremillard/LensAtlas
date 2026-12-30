"""Camera lens, 7 elements, 25.75 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (22.4734, 10.0088, 1.47454),  # 1
    (11.0857, 23.4071, None),
    (132.1196, 3.4406, 1.44491),
    (-20.0776, 0.1, None),
    (14.6176, 6.1359, 1.44491),  # 5
    (-11.7794, 0.0, None),
    (-11.7794, 0.9498, 1.47454),
    (8.4994, 0.0, None),
    (8.4994, 6.9201, 1.44491),
    (-14.7415, 1.355, None),  # 10
    (-12.2623, 4.8411, 1.47454),
    (9.4213, 1.2466, None),
    (11.3787, 4.2154, 1.44491),
    (15532.512, 2.0, None),
    (INF, 2.55, 1.47454),  # 15
    (INF, 5.795028, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5914823A/embodiment-1-lens-table-4")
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
out["f_g1"] = focal_length(build(ROWS[0:4]))
out["f_g2"] = focal_length(build(ROWS[4:10]))
out["f_g3"] = focal_length(build(ROWS[10:14]))
out["f_e3"] = focal_length(build(ROWS[4:6]))
out["f_e4"] = focal_length(build(ROWS[6:8]))
out["f_e5"] = focal_length(build(ROWS[8:10]))
print(json.dumps(out))
