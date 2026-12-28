"""US4204748A/example-1: relay lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 4.79
OBJECT_DISTANCE = 95.819

ROWS = [  # radius, thickness, index
    (82.319, 2.774, 1.68893),  # 1
    (38.391, 5.548, 1.51633),
    (-82.918, 211.769, None),
    (53.021, 4.359, 1.51633),
    (-30.961, 2.378, 1.64769),  # 5
    (-260.173, 0.396, None),
    (20.004, 4.359, 1.6223),
    (-185.609, 2.378, 1.53996),
    (15.269, 81.633, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US4204748A/example-1")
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


lens = build(ROWS, EPD, OBJECT_DISTANCE)
out = {}
out["m"] = abs(value(lens.paraxial.magnification()))
out["image"] = paraxial_focus(lens)
out["fg1"] = value(build(ROWS[0:3], 1.0).paraxial.f2())
out["fg2"] = value(build(ROWS[3:9], 1.0).paraxial.f2())
print(json.dumps(out))
