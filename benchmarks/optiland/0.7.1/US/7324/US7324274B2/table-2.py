"""US7324274B2/table-2: microscope objective, 20 elements, 2 mm, NA 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 4.9614

ROWS = [  # radius, thickness, index
    (-8.809, 1.5, 1.508551),  # 1
    (-7.995, 7.74, None),
    (-141.266, 0.75, 1.468033),
    (8.332, 12.49, None),
    (-14.64, 3.9, 1.508551),  # 5
    (-14.662, 7.1, None),
    (23.499, 2.8, 1.468033),
    (-14.659, 0.56, None),
    (-11.095, 0.75, 1.508551),
    (49.216, 0.1, None),  # 10
    (15.219, 3.2, 1.468033),
    (-18.558, 0.35, None),
    (-14.461, 0.73, 1.508551),
    (20.705, 0.15, None),
    (15.219, 3.2, 1.468033),  # 15
    (-18.558, 0.35, None),
    (-14.461, 0.73, 1.508551),
    (20.705, 0.15, None),
    (15.182, 3.2, 1.468033),
    (-18.766, 0.35, None),  # 20
    (-14.397, 0.73, 1.508551),
    (21.523, 0.2, None),
    (14.565, 4.0, 1.468033),
    (-14.01, 0.17, None),
    (-16.675, 0.7, 1.508551),  # 25
    (11.617, 0.75, None),
    (16.391, 2.6, 1.468033),
    (-27.14, 0.2, None),
    (8.642, 3.8, 1.468033),
    (-27.665, 0.7, None),  # 30
    (-15.983, 0.65, 1.508551),
    (16.822, 0.07, None),
    (11.872, 2.25, 1.468033),
    (-52.321, 0.13, None),
    (5.616, 2.0, 1.468033),  # 35
    (9.734, 0.12, None),
    (2.826, 1.5, 1.468033),
    (3.257, 0.12, None),
    (1.355, 1.6, 1.508551),
    (8.0, 0.22, 1.3788),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7324274B2/table-2")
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
