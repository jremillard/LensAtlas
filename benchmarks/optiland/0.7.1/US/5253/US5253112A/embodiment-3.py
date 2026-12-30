"""Telephoto lens with a rear converter lens that doubles its focal length. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.5168),  # 1
    (INF, 0.6, None),
    (117.2149, 14.4, 1.49782),
    (9900.1393, 0.3, None),
    (121.6819, 16.8, 1.49782),  # 5
    (-409.9357, 4.1, None),
    (-335.1684, 4.7, 1.7495),
    (478.7001, 34.7201, None),
    (105.7846, 3.5, 1.696),
    (35.547, 14.4, 1.59319),  # 10
    (180.4641, 5.0414, None),
    (-13034.117, 6.6, 1.80384),
    (-80.5737, 2.3, 1.58913),
    (119.9994, 5.1, None),
    (-174.1887, 2.3, 1.67025),  # 15
    (65.0696, 15.9559, None),
    (147.2978, 7.6, 1.49782),
    (-71.7509, 2.5, None),
    (-54.4162, 2.3, 1.8045),
    (-175.6164, 9.4, None),  # 20
    (-269.771, 5.4, 1.74),
    (-66.8426, 33.6, None),
    (INF, 2.0, 1.5168),
    (INF, 20.0, None),
    (269.2878, 3.0, 1.59507),  # 25
    (-88.9296, 5.3718, None),
    (-91.3276, 2.0, 1.79668),
    (23.1208, 1.0, None),
    (27.1235, 5.0, 1.59507),
    (-75.3031, 6.5887, None),  # 30
    (-38.6105, 2.0, 1.84042),
    (28.3545, 5.5, 1.57501),
    (-113.6458, 5.3967, None),
    (96.895, 10.0, 1.48749),
    (-27.6202, 0.2, None),  # 35
    (-353.8109, 2.5, 1.78797),
    (167.2263, 80.9255, None),  # 37
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5253112A/embodiment-3")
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
out["f_ML"] = focal_length(build(ROWS[0:24]))
out["f_R"] = focal_length(build(ROWS[24:37]))
out["fg_1"] = focal_length(build(ROWS[24:30]))
out["fg_2"] = focal_length(build(ROWS[30:33]))
out["fg_3"] = focal_length(build(ROWS[33:37]))
print(json.dumps(out))
