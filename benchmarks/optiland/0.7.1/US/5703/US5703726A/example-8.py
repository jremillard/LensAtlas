"""Camera lens, 5 elements, 5.4 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ROWS = [  # radius, thickness, index
    (91.28, 1.5, 1.56384),  # 1
    (4.7, 4.2, None),
    (-22.94, 4.0, 1.6968),
    (-7.68, 6.77, None),
    (INF, 2.72, None),  # 5
    (6.62, 2.05, 1.6968),
    (-35.09, 0.75, None),
    (-20.53, 1.5, 1.80518),
    (4.41, 0.74, None),
    (7.92, 2.0, 1.7725),  # 10
    (-7.92, 1.56, None),
    (INF, 3.02, 1.5443),
    (INF, 1.5, None),
    (INF, 0.76, 1.53338),
    (INF, 0.78, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5703726A/example-8")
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
out["bf"] = focus(lens)
out["bf_glassfree"] = None  # this program cannot calculate it
print(json.dumps(out))
