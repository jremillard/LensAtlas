"""US3572902A/table: microscope objective, 10 elements, 4.2 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 7.1374

ROWS = [  # radius, thickness, index
    (25.7, 1.0, 1.487),  # 1
    (7.84, 3.0, 1.434),
    (-6.49, 1.0, 1.617),
    (224.0, 0.2, None),
    (15.5, 1.5, 1.434),  # 5
    (111.0, 13.0, None),
    (-43.6, 2.2, 1.434),
    (-4.99, 0.8, 1.613),
    (-12.6, 0.1, None),
    (7.71, 1.6, 1.434),  # 10
    (-29.5, 0.19, None),
    (3.88, 2.1, 1.434),
    (-47.6, 0.4, 1.613),
    (14.4, 0.05, None),
    (2.21, 2.8, 1.486),  # 15
    (1.26, 0.209, None),
    (INF, 0.17, 1.5229),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3572902A/table")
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
