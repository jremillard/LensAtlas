"""US4084885A/table-1: microscope objective, 9 elements, 5 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 7.5209

ROWS = [  # radius, thickness, index
    (-8.41, 1.0, 1.58784),  # 1
    (-25.0, 2.0, 1.58406),
    (-11.86, 9.8, None),
    (38.54, 1.0, 1.7408),
    (13.98, 3.0, 1.48043),  # 5
    (-42.52, 0.2, None),
    (10.75, 6.2, 1.48043),
    (-10.66, 2.0, 1.6965),
    (-247.5, 0.22, None),
    (12.57, 4.0, 1.73335),  # 10
    (-82.28, 2.0, 1.8051),
    (200.2, 0.6, None),
    (2.611, 3.0, 1.58894),
    (3.18, 0.7, None),
    (INF, 0.17, 1.5265),  # 15
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US4084885A/table-1")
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
