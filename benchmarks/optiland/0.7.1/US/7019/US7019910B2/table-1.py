"""US7019910B2/table-1: microscope objective, 21 elements, 1.3333 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 2.3964

ROWS = [  # radius, thickness, index
    (18.313, 1.5, 1.508551),  # 1
    (-4.0356, 0.05, None),
    (-10.6695, 1.0, 1.468033),
    (1.7127, 5.5, None),
    (-30.3842, 1.0, 1.508551),  # 5
    (9.8514, 0.05, None),
    (7.192, 2.8, 1.468033),
    (-4.0071, 0.3, None),
    (-3.5732, 1.0, 1.508551),
    (27.4055, 1.8, None),  # 10
    (-41.7404, 3.5, 1.468033),
    (-7.0048, 0.1, None),
    (-34.672, 1.5, 1.508551),
    (9.9195, 0.02, None),
    (9.9195, 2.7, 1.468033),  # 15
    (-30.6023, 0.3, None),
    (-2610.3417, 1.5, 1.508551),
    (12.6456, 0.1, None),
    (12.6456, 3.4, 1.468033),
    (-11.6587, 0.1, None),  # 20
    (-23.9793, 1.5, 1.508551),
    (9.2663, 0.02, None),
    (9.2663, 2.9, 1.468033),
    (-23.172, 0.1, None),
    (58.9093, 2.4, 1.468033),  # 25
    (-9.8492, 0.02, None),
    (-9.8492, 1.5, 1.508551),
    (71.0504, 0.2, None),
    (15.0571, 2.6, 1.468033),
    (-10.4603, 0.02, None),  # 30
    (-10.4603, 1.4, 1.508551),
    (63.2383, 0.5, None),
    (6.3932, 2.5, 1.468033),
    (-15.2835, 0.02, None),
    (-15.2835, 1.1, 1.508551),  # 35
    (13.0257, 0.1, None),
    (3.3054, 2.1, 1.468033),
    (-116.3432, 0.02, None),
    (-116.3432, 0.7, 1.508551),
    (5.1142, 0.2, None),  # 40
    (1.007, 1.02, 1.508551),
    (1.007, 0.418, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7019910B2/table-1")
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
