"""Camera lens, 7 elements, 1 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (7.929, 0.28, 1.7725),  # 1
    (2.467, 0.57, None),
    (4.528, 0.82, 1.80517),
    (-10.587, 0.04, None),
    (2.793, 0.19, 1.7725),  # 5
    (1.023, 1.07, None),
    (INF, 0.61, None),
    (-3.218, 1.05, 1.71299),
    (-2.322, 0.36, None),
    (INF, 0.85, None),  # 10
    (197.034, 0.25, 1.80517),
    (1.868, 1.11, 1.71299),
    (-3.475, 0.04, None),
    (2.892, 0.73, 1.7725),
    (2807.55, 0.0, None),  # 15
    (INF, 0.96, 1.51632),
    (INF, 1.56, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6549344B2/example-3")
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
