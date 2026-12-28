"""US7050223B1/table-7: microscope objective, 18 elements, 1.33 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1  # not given here
EPD = 2.4001

ROWS = [  # radius, thickness, index
    (31.4479, 1.7, 1.499683),  # 1
    (-3.4871, 1.01, 1.462093),
    (4.5195, 7.3016, None),
    (-14.9886, 1.0, 1.499683),
    (5.397, 2.32, 1.462093),  # 5
    (-3.5393, 1.0, 1.499683),
    (6.0019, 1.5628, None),
    (767.1858, 2.2117, 1.499683),
    (14.2067, 3.0, 1.462093),
    (-13.2319, 0.2, None),  # 10
    (29.6393, 2.5, 1.462093),
    (-10.6335, 0.1, None),
    (-54.4105, 1.5, 1.499683),
    (8.6827, 4.52, 1.462093),
    (-9.6857, 1.5, 1.499683),  # 15
    (-48.8685, 0.2, None),
    (13.1275, 3.91, 1.462093),
    (-9.6704, 1.5, 1.499683),
    (5.8544, 4.01, 1.462093),
    (-17.398, 0.4, None),  # 20
    (5.5472, 4.01, 1.462093),
    (-7.1241, 1.2, 1.499683),
    (3.5785, 0.1, None),
    (2.4758, 1.6752, 1.462093),
    (13.2444, 0.1, None),  # 25
    (1.0164, 0.9862, 1.499683),
    (1.0196, 0.3913, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7050223B1/table-7")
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
