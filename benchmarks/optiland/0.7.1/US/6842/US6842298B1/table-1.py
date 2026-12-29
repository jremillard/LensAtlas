"""US6842298B1/table-1: catadioptric microscope objective, 12 elements, 9.3753 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193304  # um
STOP = 1
EPD = 15.001

ROWS = [  # radius, thickness, index
    (INF, 15.188841, None),  # 1: stop
    (-81.627908, 3.5, 1.560287),
    (-18.040685, 22.449116, None),
    (18.74457, 2.0, 1.560287),
    (795.137592, 1.998104, None),  # 5
    (84.996662, 5.0, 1.560287),
    (40.302422, 97.532362, None),
    (-78.567476, 5.0, 1.560287),
    (-132.110046, -5.0, "mirror"),
    (-78.567476, -97.532362, None),  # 10
    (40.302422, -5.0, 1.560287),
    (84.996662, 5.0, "mirror"),
    (40.302422, 97.532362, None),
    (-78.567476, 5.0, 1.560287),
    (-132.110046, 14.180612, None),  # 15
    (41.906043, 2.999944, 1.560287),
    (-19.645329, 0.499948, None),
    (10.206534, 6.643053, 1.560287),
    (6.314274, 5.385248, None),
    (-6.571777, 8.442713, 1.560287),  # 20
    (-11.608676, 19.085531, None),
    (29.380754, 2.999908, 1.560287),
    (25.288697, 4.186877, None),
    (55.554188, 6.84081, 1.560287),
    (-51.735654, 0.5, None),  # 25
    (53.425082, 5.141563, 1.560287),
    (-275.827116, 0.5, None),
    (27.209707, 5.295973, 1.560287),
    (85.400041, 0.5, None),
    (13.757522, 6.782701, 1.560287),  # 30
    (69.464423, 8.236734, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6842298B1/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            material = "mirror"
        else:
            material = IdealMaterial(index) if index else "air"
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=material,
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
out["bf"] = abs(paraxial_focus(lens))
print(json.dumps(out))
