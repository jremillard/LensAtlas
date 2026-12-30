"""Zoom lens, 10 elements, 36.527 to 68.917 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (34.338, 48.30193),
    2: (15.595, 57.80177),
    3: (1.538, 71.2443),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (67.533, 8.2, 1.4911),  # 1
        (293.759, 0.7, None),
        (140.24, 1.5, 1.4911),
        (22.775, 7.0, None),
        (-175.452, 1.5, 1.4911),  # 5
        (32.226, 5.7, None),
        (33.139, 3.9, 1.5914),
        (89.304, d8, None),
        (49.613, 6.5, 1.5014),
        (-28.258, 1.0, 1.5914),  # 10
        (-123.425, 0.1, None),
        (30.907, 3.5, 1.4911),
        (188.671, 0.1, None),
        (22.455, 2.5, 1.6583),
        (39.238, 4.0, None),  # 15
        (209.734, 1.0, 1.7234),
        (18.146, 5.2, None),
        (106.97, 3.8, 1.4911),
        (-35.294, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653872A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
