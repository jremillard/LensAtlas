"""Endoscope objective, 4 elements, 1.04766 mm, f/5.899. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.052  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3072, 1.88815),  # 1
    (0.711, 0.5222, None),
    (3.8392, 1.6897, 1.83945),
    (-1.6442, 0.0461, None),
    (INF, 0.0461, None),  # 5
    (INF, 1.2289, 1.523),
    (INF, 0.0768, None),
    (2.9076, 1.106, 1.75844),
    (-1.5669, 0.4608, 1.97189),
    (-5.477, 0.3072, None),  # 10
    (INF, 1.0753, 1.51825),
    (INF, 0.015, 1.515),
    (INF, 0.768, 1.6135),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9939627B2/example-4")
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
