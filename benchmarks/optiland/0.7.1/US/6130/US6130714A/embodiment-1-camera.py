"""Camera lens, 7 elements, 4.24 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.21  # no value depends on it

ROWS = [  # radius, thickness, index
    (22.0, 2.2, 1.78472),  # 1
    (-167.733, 0.1, None),
    (15.328, 1.0, 1.7725),
    (5.731, 3.89, None),
    (-6.787, 1.5, 1.6516),  # 5
    (-56.816, 11.55, None),
    (11.004, 1.3, 1.755),
    (-40.098, 0.1, None),
    (8.686, 1.4, 1.6968),
    (-15.529, 0.19, None),  # 10
    (-8.663, 0.8, 1.68893),
    (6.178, 1.17, None),
    (41.44, 1.5, 1.7725),
    (-7.889, 0.8, None),
    (INF, 5.6, 1.51633),  # 15
    (INF, 0.4, None),
    (INF, 2.5, 1.51633),
    (INF, 2.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6130714A/embodiment-1-camera")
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
print(json.dumps(out))
