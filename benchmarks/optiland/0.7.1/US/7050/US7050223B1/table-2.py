"""US7050223B1/table-2: microscope objective, 16 elements, 1.33 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 2.4

ROWS = [  # radius, thickness, index
    (-5.6344, 1.0, 1.468033),  # 1
    (2.76, 1.8, 1.508551),
    (-16.0258, 8.7871, None),
    (-15.8712, 1.0, 1.508551),
    (6.5982, 2.3, 1.468033),  # 5
    (-3.2133, 1.0, 1.508551),
    (4.8385, 2.5134, None),
    (13.7614, 5.0, 1.468033),
    (-8.6308, 0.3, None),
    (-53.0171, 1.5, 1.508551),  # 10
    (7.1436, 4.5, 1.468033),
    (-5.9362, 1.5, 1.508551),
    (-28.4123, 0.3, None),
    (11.1917, 3.5, 1.468033),
    (-7.8911, 1.5, 1.508551),  # 15
    (5.4344, 3.9, 1.468033),
    (-19.0418, 0.3, None),
    (5.4508, 4.0, 1.468033),
    (-6.4887, 1.2, 1.508551),
    (5.499, 0.13, None),  # 20
    (2.5295, 1.7655, 1.468033),
    (13.2322, 0.1, None),
    (0.922, 0.82, 1.508551),
    (0.798, 0.4715, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7050223B1/table-2")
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
