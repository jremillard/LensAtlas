"""US4084885A/table-3: microscope objective, 9 elements, 3.175 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 5.0824

ROWS = [  # radius, thickness, index
    (-5.564, 0.65, 1.58784),  # 1
    (-150.0, 1.3, 1.58406),
    (-9.587, 6.22, None),
    (23.792, 0.65, 1.7408),
    (8.019, 1.9, 1.48043),  # 5
    (-21.618, 0.13, None),
    (7.517, 3.95, 1.48043),
    (-7.442, 1.3, 1.6965),
    (-114.7, 0.13, None),
    (7.815, 2.55, 1.7335),  # 10
    (-50.93, 1.3, 1.8051),
    (698.9, 0.38, None),
    (1.946, 1.9, 1.58894),
    (2.453, 0.3, None),
    (INF, 0.17, 1.526),  # 15
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US4084885A/table-3")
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
