"""Telescope for image-stabilized binoculars. Optiland 0.7.1.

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
    (86.12, 7.0, 1.516797),  # 1
    (-56.32, 2.0, 1.581437),
    (-224.13, 28.25, None),
    (-281.8, 2.0, 1.516797),
    (486.51, 28.49, None),  # 5
    (INF, 37.18, 1.620037),
    (INF, 0.8, None),
    (INF, 58.58, 1.56883),
    (INF, 54.37, None),
    (INF, 4.89, None),  # 10
    (-55.65, 1.6, 1.784713),
    (32.76, 3.0, None),
    (INF, 5.5, 1.620407),
    (-26.14, 0.4, None),
    (43.42, 5.7, 1.6968),  # 15
    (-43.42, 0.4, None),
    (24.76, 8.5, 1.6968),
    (-24.76, 1.6, 1.784713),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6795247B2/embodiment-2")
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
out["fo"] = focal_length(build(ROWS[0:9]))
out["fo1"] = focal_length(build(ROWS[0:3]))
print(json.dumps(out))
