"""US7050223B1/table-8: microscope objective, 18 elements, 1.33 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1  # not given here
EPD = 2.3999

ROWS = [  # radius, thickness, index
    (45.2603, 1.7, 1.499683),  # 1
    (-3.1827, 1.0, 1.462093),
    (4.7881, 7.2255, None),
    (-18.3383, 1.0, 1.499683),
    (5.504, 2.3, 1.414963),  # 5
    (-3.89, 1.0, 1.499683),
    (6.3024, 2.111, None),
    (380.5331, 1.9205, 1.499683),
    (13.8729, 3.0, 1.462093),
    (-12.4744, 0.2, None),  # 10
    (29.0722, 2.5, 1.462093),
    (-11.1475, 0.1, None),
    (-79.4258, 1.5, 1.499683),
    (8.2853, 4.5, 1.462093),
    (-9.5611, 1.5, 1.499683),  # 15
    (-37.7683, 0.2, None),
    (13.513, 3.9, 1.462093),
    (-10.1688, 1.5, 1.499683),
    (6.2094, 4.0, 1.462093),
    (-20.5139, 0.4, None),  # 20
    (5.6057, 4.0, 1.462093),
    (-7.5483, 1.2, 1.499683),
    (2.4795, 1.6852, 1.462093),
    (-153.0501, 0.1, None),
    (1.0066, 1.0912, 1.499683),  # 25
    (1.1597, 0.3853, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7050223B1/table-8")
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
