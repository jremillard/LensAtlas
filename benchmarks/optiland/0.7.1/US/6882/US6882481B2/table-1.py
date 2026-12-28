"""US6882481B2/table-1: microscope objective, 8 elements, 2 mm, NA 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here
EPD = 5.0121

ROWS = [  # radius, thickness, index
    (5.936084, 4.9991, 1.855096),  # 1
    (5.077138, 4.5744, None),
    (-1.821953, 5.7338, 1.855096),
    (8.9337, 4.9624, 1.487937),
    (-4.679245, 0.0499, None),  # 5
    (77.58103, 1.9936, 1.677639),
    (6.375041, 4.8393, 1.487937),
    (-15.51697, 9.7941, None),
    (9.925674, 3.0, 1.59447),
    (73.32433, 0.05, None),  # 10
    (5.809166, 5.8622, 1.808316),
    (5.209411, 0.05, None),
    (1.277184, 1.6109, 1.554399),
    (INF, 0.16, 1.518),
    (INF, 0.17, 1.524576),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6882481B2/table-1")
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
