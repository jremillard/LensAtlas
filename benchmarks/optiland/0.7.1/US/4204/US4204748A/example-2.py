"""US4204748A/example-2: relay lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 4.89
OBJECT_DISTANCE = 97.726

ROWS = [  # radius, thickness, index
    (86.711, 2.689, 1.68893),  # 1
    (39.276, 5.762, 1.48749),
    (-66.872, 213.43, None),
    (48.194, 4.556, 1.51633),
    (-32.508, 2.42, 1.64769),  # 5
    (-296.368, 0.668, None),
    (24.488, 5.232, 1.6223),
    (-68.46, 2.896, 1.53996),
    (17.498, 77.136, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US4204748A/example-2")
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
