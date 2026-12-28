"""US4084885A/table-2: microscope objective, 9 elements, 5 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 7.4881

ROWS = [  # radius, thickness, index
    (-8.0, 1.0, 1.55232),  # 1
    (-43.55, 2.0, 1.54765),
    (-11.196, 9.8, None),
    (41.4, 1.0, 1.74098),
    (16.807, 3.0, 1.43388),  # 5
    (-37.25, 0.2, None),
    (10.431, 6.2, 1.43388),
    (-10.897, 2.0, 1.69632),
    (-71.433, 0.2, None),
    (11.955, 4.0, 1.7337),  # 10
    (-33.982, 2.0, 1.8046),
    (110.7, 0.56, None),
    (2.668, 3.0, 1.61484),
    (2.999, 0.4, None),
    (INF, 0.17, 1.52278),  # 15
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US4084885A/table-2")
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
out["fg1"] = value(build(ROWS[12:14], 1.0).paraxial.f2())
out["fg2"] = value(build(ROWS[9:12], 1.0).paraxial.f2())
out["fg3"] = value(build(ROWS[6:9], 1.0).paraxial.f2())
out["fg4"] = value(build(ROWS[3:6], 1.0).paraxial.f2())
out["fg5"] = value(build(ROWS[0:3], 1.0).paraxial.f2())
print(json.dumps(out))
