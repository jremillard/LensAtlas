"""US7019910B2/table-4: microscope objective, 19 elements, 1.3333 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 2.3966

ROWS = [  # radius, thickness, index
    (17.902, 1.7, 1.508551),  # 1
    (-3.5153, 0.05, None),
    (-5.0394, 1.0, 1.468033),
    (1.7885, 5.8, None),
    (35.5321, 1.0, 1.508551),  # 5
    (6.9364, 0.05, None),
    (6.0687, 2.8, 1.468033),
    (-4.1771, 0.3, None),
    (-3.787, 1.0, 1.508551),
    (11.6312, 1.9, None),  # 10
    (-897.4094, 4.7, 1.468033),
    (-6.904, 0.1, None),
    (-93.5331, 1.5, 1.508551),
    (9.4168, 0.02, None),
    (9.4168, 3.3, 1.468033),  # 15
    (-20.3658, 0.2, None),
    (140.7178, 1.5, 1.508551),
    (8.5251, 0.02, None),
    (8.5251, 4.1, 1.468033),
    (-11.8848, 0.2, None),  # 20
    (-15.6216, 1.5, 1.508551),
    (7.887, 0.02, None),
    (7.887, 3.0, 1.468033),
    (-101.2944, 0.2, None),
    (12.9844, 3.0, 1.468033),  # 25
    (-9.8461, 0.02, None),
    (-9.8461, 1.5, 1.508551),
    (64.0972, 0.4, None),
    (6.828, 2.8, 1.468033),
    (-12.1721, 0.02, None),  # 30
    (-12.1721, 1.2, 1.508551),
    (10.7848, 0.1, None),
    (3.2531, 2.2, 1.468033),
    (-27.0607, 0.02, None),
    (-27.0607, 0.7, 1.508551),  # 35
    (5.4908, 0.1, None),
    (0.95, 0.96, 1.508551),
    (1.007, 0.42, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7019910B2/table-4")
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
