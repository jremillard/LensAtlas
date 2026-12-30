"""Camera lens with teleconverter, 7 elements, 141 mm, f/4. Optiland 0.7.1.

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
    (INF, 2.35, None),
    (100.45, 1.93, 1.804),
    (49.15, 1.2, None),  # 10
    (45.92, 7.32, 1.58144),
    (-36.75, 1.22, None),
    (-36.37, 1.93, 1.804),
    (180.95, 83.83, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4643536A/example-2-with-master-lens")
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
