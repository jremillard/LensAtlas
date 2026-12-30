"""Camera lens, 9 elements, 16.67 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.83  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.6, 6.0, 1.75729),  # 1
    (194.46, 0.2, None),
    (48.56, 1.64, 1.49027),
    (18.23, 6.67, None),
    (-79.44, 1.51, 1.48996),  # 5
    (16.15, 36.26, None),
    (INF, 24.19, None),
    (-143.68, 4.68, 1.50258),
    (-40.74, 0.36, None),
    (-2678.29, 2.13, 1.84413),  # 10
    (41.18, 7.87, 1.497),
    (-67.56, 0.2, None),
    (62.84, 7.35, 1.603),
    (-43.51, 2.28, 1.84101),
    (-110.92, 0.2, None),  # 15
    (38.46, 6.19, 1.43425),
    (-103.02, 0.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.51633),
    (INF, 6.811189, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621641B2/embodiment-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 17, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[16:-1])
print(json.dumps(out))
