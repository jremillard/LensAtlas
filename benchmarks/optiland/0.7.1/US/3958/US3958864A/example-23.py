"""Camera lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.91258, 0.061001, 1.66787),  # 1
    (0.67632, 0.325923, None),
    (-1.72515, 0.354358, 1.5781),
    (-1.35142, 0.176911, None),
    (0.96714, 0.088581, 1.744),  # 5
    (0.59037, 0.237079, None),
    (0.878, 0.109338, 1.74367),
    (3.11418, 0.131277, None),
    (1.09391, 0.126153, 1.68135),
    (-1.36081, 0.093002, None),  # 10
    (-0.93251, 0.157181, 1.48842),
    (0.86196, 0.055386, None),
    (-5.5414, 0.036662, 1.80031),
    (0.6614, 0.133165, 1.51009),
    (-0.73466, 0.002002, None),  # 15
    (-11.12371, 0.066729, 1.7147),
    (-1.5751, 1.3547, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-23")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
