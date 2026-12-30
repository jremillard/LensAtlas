"""Camera lens, 16 elements, 5.1 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.26  # no value depends on it

ROWS = [  # radius, thickness, index
    (51.631, 2.0, 1.88299),  # 1
    (27.76, 8.7, None),
    (49.26, 1.9, 1.816),
    (30.557, 6.37, None),
    (74.057, 1.8, 1.816),  # 5
    (37.052, 6.82, None),
    (235.435, 9.61, 1.48749),
    (-40.203, 2.05, None),
    (203.085, 14.45, 1.48749),
    (-35.532, 0.12, None),  # 10
    (-86.641, 1.7, 1.88299),
    (25.267, 5.07, None),
    (101.753, 16.08, 1.7215),
    (-19.721, 2.0, 1.497),
    (23.119, 32.69, None),  # 15
    (136.138, 1.96, 1.72915),
    (16.985, 6.14, 1.5927),
    (-94.538, 5.4, None),
    (INF, 23.86, None),
    (211.813, 9.0, 1.48749),  # 20
    (-32.152, 1.0, None),
    (-92.782, 2.0, 1.88299),
    (37.256, 8.0, 1.497),
    (-53.375, 1.0, None),
    (93.692, 2.0, 1.88299),  # 25
    (32.504, 7.0, 1.497),
    (-74.126, 0.12, None),
    (30.818, 6.5, 1.48749),
    (-127.097, 0.0, None),
    (INF, 33.0, 1.60859),  # 30
    (INF, 13.2, 1.5168),
    (INF, 9.61, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6791765B2/embodiment-4")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
