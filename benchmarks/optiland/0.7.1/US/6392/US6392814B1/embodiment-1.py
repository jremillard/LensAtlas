"""US6392814B1/embodiment-1: microscope objective, 24 elements, 4.02 mm, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 4.421

ROWS = [  # radius, thickness, index
    (-28.1701, 2.0, 1.508569),  # 1
    (-4.5665, 1.3, 1.468016),
    (5.6201, 2.5, None),
    (-6.0366, 1.3, 1.468016),
    (25.3738, 3.1, 1.508569),  # 5
    (-8.1297, 0.3, None),
    (11.8642, 3.2, 1.508569),
    (-11.1236, 1.9, 1.468016),
    (38.8726, 11.5, None),
    (-8.3953, 1.35, 1.508569),  # 10
    (301.0727, 3.2, 1.468016),
    (-9.2155, 0.11, None),
    (45.5926, 1.3, 1.508569),
    (11.2815, 4.5, 1.474122),
    (-10.8989, 1.3, 1.508569),  # 15
    (13.8401, 1.5, None),
    (26.2162, 4.5, 1.468016),
    (-7.7813, 1.3, 1.508569),
    (14.8275, 1.1, None),
    (17.1234, 5.25, 1.468016),  # 20
    (-9.8383, 1.3, 1.508569),
    (13.7278, 4.5, 1.468016),
    (-64.334, 0.1, None),
    (28.3871, 4.55, 1.468016),
    (-17.6252, 1.35, 1.519923),  # 25
    (15.483, 4.9, 1.468016),
    (-50.5372, 0.15, None),
    (24.736, 4.5, 1.468016),
    (-15.6025, 1.3, 1.508569),
    (-47.9329, 0.15, None),  # 30
    (20.8995, 3.1, 1.468016),
    (46.04, 0.1, None),
    (9.2053, 4.1, 1.468016),
    (127.5017, 1.3, 1.508569),
    (24.4298, 7.485, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6392814B1/embodiment-1")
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
