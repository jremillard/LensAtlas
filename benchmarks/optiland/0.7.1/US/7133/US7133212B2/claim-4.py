"""US7133212B2/claim-4: immersion microscope objective, 10 elements, 2.61 mm, NA 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here
EPD = 5.217

ROWS = [  # radius, thickness, index
    (4.9403, 4.36, 1.75453),  # 1
    (2.8184, 1.68, None),
    (-3.3497, 11.99, 1.82017),
    (-11.715, 0.12, None),
    (23.714, 1.2, 1.75453),  # 5
    (7.1821, 6.37, 1.43496),
    (-5.8715, 1.11, 1.55099),
    (-13.626, 0.26, None),
    (14.749, 3.92, 1.43985),
    (-16.43, 1.37, 1.64132),  # 10
    (11.465, 6.02, 1.43985),
    (-10.902, 0.05, None),
    (10.145, 3.03, 1.53019),
    (52.33, 0.1, None),
    (5.0845, 4.32, 1.75453),  # 15
    (8.9125, 2.0, 1.33),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7133212B2/claim-4")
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
