"""US6392814B1/embodiment-2: microscope objective, 24 elements, 4.02 mm, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 4.4238

ROWS = [  # radius, thickness, index
    (-27.9908, 2.0, 1.508569),  # 1
    (-4.5599, 1.3, 1.468016),
    (5.596, 2.5, None),
    (-6.0579, 1.3, 1.468016),
    (24.7625, 3.1, 1.508569),  # 5
    (-8.196, 0.3, None),
    (11.741, 3.2, 1.508569),
    (-11.0686, 1.9, 1.468016),
    (41.5761, 11.5, None),
    (-8.329, 1.35, 1.508569),  # 10
    (648.1708, 3.2, 1.468016),
    (-9.1794, 0.11, None),
    (49.6395, 1.3, 1.508569),
    (11.7254, 4.5, 1.474122),
    (-11.1782, 1.3, 1.508569),  # 15
    (14.0609, 1.5, None),
    (27.1941, 4.8, 1.468016),
    (-7.6954, 1.3, 1.508569),
    (15.1415, 1.1, None),
    (17.4204, 6.2, 1.468016),  # 20
    (-9.8793, 1.3, 1.508569),
    (14.5208, 4.5, 1.468016),
    (-65.6196, 0.1, None),
    (28.8393, 4.9, 1.468016),
    (-17.5122, 1.35, 1.519923),  # 25
    (16.2574, 4.9, 1.468016),
    (-46.0073, 0.15, None),
    (25.513, 5.7, 1.468016),
    (-15.0958, 1.3, 1.508569),
    (-56.5862, 0.15, None),  # 30
    (20.3411, 3.1, 1.468016),
    (44.8702, 0.1, None),
    (9.213, 4.1, 1.468016),
    (127.5017, 1.3, 1.508569),
    (26.5625, 7.485, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6392814B1/embodiment-2")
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
