"""Camera lens, 9 elements, 4.1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.21  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.335, 1.2, 1.80518),  # 1
    (9.757, 0.44, None),
    (11.554, 3.1, 1.60311),
    (-66.121, 0.7, None),
    (INF, 0.8, 1.83481),  # 5
    (4.806, 1.69, None),
    (-25.898, 0.8, 1.6968),
    (7.983, 0.1, None),
    (7.247, 1.7, 1.84666),
    (INF, 10.03, None),  # 10
    (5.953, 1.3, 1.7725),
    (INF, 1.23, None),
    (-7.328, 0.8, 1.78472),
    (7.328, 0.31, None),
    (-170.0, 1.3, 1.72916),  # 15
    (-7.672, 0.1, None),
    (13.219, 1.5, 1.72916),
    (-10.101, 1.0, None),
    (INF, 5.0, 1.51633),
    (INF, 0.4, None),  # 20
    (INF, 2.5, 1.51633),
    (INF, 2.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6130714A/embodiment-2-camera")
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
