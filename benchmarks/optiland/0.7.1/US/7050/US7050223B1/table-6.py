"""US7050223B1/table-6: microscope objective, 18 elements, 1.33 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1  # not given here
EPD = 2.4

ROWS = [  # radius, thickness, index
    (76.4922, 1.7, 1.499683),  # 1
    (-3.203, 1.0, 1.462093),
    (4.7127, 7.2445, None),
    (-16.8497, 1.0, 1.499683),
    (5.4666, 2.3, 1.462093),  # 5
    (-3.735, 1.0, 1.499683),
    (6.2505, 1.942, None),
    (731.5254, 2.0, 1.499683),
    (14.4505, 3.0, 1.462093),
    (-12.8003, 0.2, None),  # 10
    (29.5998, 2.5, 1.462093),
    (-11.0979, 0.1, None),
    (-67.3707, 1.5, 1.499683),
    (8.0263, 4.5, 1.462093),
    (-9.6623, 1.5, 1.499683),  # 15
    (-40.8014, 0.2, None),
    (13.4739, 3.9, 1.462093),
    (-10.148, 1.5, 1.499683),
    (6.1526, 4.0, 1.462093),
    (-19.087, 0.4, None),  # 20
    (5.5523, 4.0, 1.462093),
    (-7.3997, 1.2, 1.499683),
    (2.4823, 1.5523, 1.462093),
    (-49.3954, 0.1, None),
    (1.0087, 1.0852, 1.499683),  # 25
    (1.1202, 0.4004, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7050223B1/table-6")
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
