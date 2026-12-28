"""US7019910B2/table-2: microscope objective, 16 elements, 3.1746 mm, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 3.5219

ROWS = [  # radius, thickness, index
    (-7.184, 1.45, 1.508551),  # 1
    (-4.663, 0.07, None),
    (-4.808, 1.1, 1.468033),
    (4.808, 0.23, None),
    (5.304, 1.6, 1.508551),  # 5
    (10.147, 10.75, None),
    (INF, 3.2, 1.468033),
    (-9.841, 0.2, None),
    (-48.002, 1.85, 1.508551),
    (11.542, 2.401, None),  # 10
    (INF, 2.0, 1.508551),
    (15.505, 0.07, None),
    (13.243, 5.8, 1.468033),
    (-9.697, 0.5, None),
    (-8.878, 2.0, 1.508551),  # 15
    (19.52, 0.08, None),
    (19.519, 5.0, 1.468033),
    (-19.519, 0.2, None),
    (29.454, 5.5, 1.468033),
    (-15.102, 0.17, None),  # 20
    (-14.742, 2.0, 1.508551),
    (15.642, 0.36, None),
    (16.51, 4.9, 1.468033),
    (-44.046, 0.2, None),
    (16.433, 6.02, 1.468033),  # 25
    (-21.292, 0.22, None),
    (-20.111, 2.0, 1.508551),
    (9.922, 0.24, None),
    (10.203, 5.34, 1.468033),
    (-36.517, 0.3, None),  # 30
    (8.912, 3.2, 1.508551),
    (31.861, 7.7, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7019910B2/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
