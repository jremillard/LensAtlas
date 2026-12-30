"""Camera lens with teleconverter, 7 elements, 163 mm, f/4.6. Optiland 0.7.1.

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
    (34.14, 12.06, 1.7725),  # 1
    (110.8, 2.4, None),
    (-177.63, 5.79, 1.72151),
    (29.84, 3.31, None),
    (242.93, 1.88, 1.58144),  # 5
    (31.81, 9.65, 1.8061),
    (-81.83, 2.9, None),
    (INF, 2.41, None),
    (75.87, 1.21, 1.883),
    (38.56, 1.23, None),  # 10
    (35.91, 11.98, 1.5927),
    (-32.96, 1.07, None),
    (-32.84, 1.21, 1.883),
    (164.72, 91.91, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4643536A/example-3-with-master-lens")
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
