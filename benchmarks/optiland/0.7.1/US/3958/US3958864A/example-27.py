"""Camera lens, 10 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.98647, 0.064579, 1.62299),  # 1
    (0.79363, 0.310662, None),
    (-6.94281, 0.286521, 1.68893),
    (-3.5316, 0.00388, None),
    (0.97595, 0.058213, 1.78443),  # 5
    (0.57542, 0.268147, None),
    (1.02113, 0.157717, 1.744),
    (-5.43523, 0.118089, None),
    (-3.44865, 0.122462, 1.744),
    (-1.62973, 0.178071, 1.6425),  # 10
    (-1.04242, 0.077015, None),
    (1.3131, 0.076984, 1.691),
    (1.40548, 0.126435, None),
    (-0.75532, 0.041384, 1.84666),
    (2.18656, 0.063707, None),  # 15
    (-1.75314, 0.122479, 1.713),
    (-0.6589, 0.002217, None),
    (7.04544, 0.154131, 1.744),
    (-1.39672, 1.2586, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-27")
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
