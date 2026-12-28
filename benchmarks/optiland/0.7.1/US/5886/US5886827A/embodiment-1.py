"""US5886827A/embodiment-1: microscope objective, 10 elements, 2 mm, NA 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 4.9999

ROWS = [  # radius, thickness, index
    (-8.243, 0.65, 1.6129),  # 1
    (9.153, 10.384, None),
    (-84.45, 7.0, 1.8607),
    (-17.22, 15.615, None),
    (15.106, 4.65, 1.4339),  # 5
    (-109.01, 1.15, 1.6716),
    (11.424, 6.4, 1.4339),
    (-22.31, 0.1, None),
    (23.312, 1.25, 1.8607),
    (9.334, 4.25, 1.4342),  # 10
    (117.99, 1.445, None),
    (12.0, 2.65, 1.5691),
    (22.68, 0.1, None),
    (6.454, 2.9, 1.5691),
    (9.491, 0.1, None),  # 15
    (3.454, 5.045, 1.5932),
    (INF, 0.21, 1.515),
    (INF, 0.17, 1.5222),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5886827A/embodiment-1")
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
