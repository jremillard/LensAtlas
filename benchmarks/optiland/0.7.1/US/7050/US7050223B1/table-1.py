"""US7050223B1/table-1: microscope objective, 16 elements, 1.6 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 2.88

ROWS = [  # radius, thickness, index
    (-11.7442, 1.0, 1.468033),  # 1
    (3.9748, 1.8, 1.508551),
    (-35.5703, 10.5044, None),
    (-17.1649, 1.8, 1.468033),
    (-4.9685, 1.0, 1.508551),  # 5
    (4.5852, 2.4491, None),
    (15.3526, 1.5, 1.508551),
    (7.9818, 3.6991, 1.468033),
    (-8.0439, 0.5, None),
    (-46.0867, 1.5, 1.508551),  # 10
    (5.5509, 4.7, 1.468033),
    (-6.9453, 1.5, 1.508551),
    (-55.5878, 0.3, None),
    (9.8177, 3.3, 1.468033),
    (-6.5944, 1.5, 1.508551),  # 15
    (5.2007, 3.0, 1.468033),
    (-23.3873, 0.3, None),
    (5.4651, 4.0, 1.468033),
    (-6.6947, 1.2, 1.508551),
    (8.4514, 0.15, None),  # 20
    (2.6823, 1.779, 1.468033),
    (14.1404, 0.1, None),
    (0.9149, 0.8568, 1.508551),
    (0.7759, 0.4424, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7050223B1/table-1")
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
