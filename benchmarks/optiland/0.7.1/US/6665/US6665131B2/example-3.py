"""Scanner lens, 14 elements, 103.013 mm, magnification -0.8664. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 164.135  # of the object

ROWS = [  # radius, thickness, index
    (219.77254, 5.0, 1.49926),  # 1
    (-148.18935, 2.0, 1.518723),
    (1750.9773, 0.2, None),
    (53.00255, 2.0, 1.529262),
    (27.99461, 7.0, 1.595274),  # 5
    (132.47971, 0.2, None),
    (37.69956, 6.3, 1.595274),
    (311.50498, 2.0, 1.516786),
    (18.49513, 5.5, 1.595274),
    (22.01468, 12.5, None),  # 10
    (INF, 12.4, None),
    (-21.63225, 5.4, 1.529262),
    (-17.30809, 2.1, 1.549827),
    (-186.40078, 6.5, 1.595274),
    (-37.62083, 0.2, None),  # 15
    (-141.20924, 7.0, 1.595274),
    (-28.30091, 2.0, 1.529262),
    (-49.04503, 0.2, None),
    (-1966.1119, 2.0, 1.518723),
    (54.10193, 6.5, 1.49926),  # 20
    (-168.57398, 50.0, None),
    (INF, 0.8, 1.520327),
    (INF, 83.04617, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665131B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
