"""Camera lens, 7 elements, 59.6 mm, f/5.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.11, 5.61, 1.7725),  # 1
    (34.56, 0.85, None),
    (-46.22, 1.68, 1.72151),
    (11.68, 1.13, None),
    (58.69, 0.68, 1.58144),  # 5
    (11.9, 3.67, 1.8061),
    (-26.53, 1.04, None),
    (INF, 1.5, None),
    (-71.67, 1.64, 1.68893),
    (-13.02, 0.95, None),  # 10
    (-11.68, 0.7, 1.883),
    (35.73, 0.09, None),
    (22.85, 2.12, 1.53256),
    (-41.41, 36.150414, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5319405A/master-and-conversion-lens")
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
