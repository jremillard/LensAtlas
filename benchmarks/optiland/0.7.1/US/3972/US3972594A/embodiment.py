"""Camera lens, 11 elements, 100 mm. Optiland 0.7.1.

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
    (193.18, 24.59, 1.6779),  # 1
    (352.41, 0.55, None),
    (122.79, 8.2, 1.7859),
    (61.26, 35.08, None),
    (110.06, 8.2, 1.7859),  # 5
    (59.59, 10.93, None),
    (110.79, 5.46, 1.7859),
    (58.86, 10.93, None),
    (164.65, 19.6, 1.57501),
    (-932.08, 0.82, None),  # 10
    (172.18, 5.46, 1.6968),
    (47.67, 38.4, 1.5927),
    (-76.78, 8.74, None),
    (-140.51, 35.78, 1.8044),
    (-71.22, 5.46, 1.84666),  # 15
    (340.15, 4.37, None),
    (-266.73, 14.59, 1.618),
    (-76.4, 0.82, None),
    (-547.36, 15.57, 1.618),
    (-111.26, 202.1334, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3972594A/embodiment")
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
out["f_a"] = focal_length(build(ROWS[0:4]))
print(json.dumps(out))
