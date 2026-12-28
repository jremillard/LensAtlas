"""US3592530A/table-6: microscope objective, 6 elements, 6.99 mm, NA 0.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here
EPD = 6.9875

ROWS = [  # radius, thickness, index
    (-11.32, 1.2, 1.67764),  # 1
    (-17.6, 0.3, None),
    (INF, 1.5, 1.57486),
    (-23.392, 30.3, None),
    (10.55, 2.2, 1.57086),  # 5
    (-10.55, 0.9, 1.79192),
    (211.88, 0.2, None),
    (7.877, 1.65, 1.57125),
    (43.29, 0.3, None),
    (5.05, 6.0, 1.57125),  # 10
    (3.03, 0.594, None),
    (INF, 0.17, 1.52491),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3592530A/table-6")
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
