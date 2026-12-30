"""Camera lens, 9 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (280.171, 26.408, 1.51874),  # 1
    (1566.384, 0.408, None),
    (146.351, 9.184, 1.56873),
    (61.974, 30.776, None),
    (210.804, 7.388, 1.54041),  # 5
    (72.03, 34.245, None),
    (209.388, 57.102, 1.80518),
    (-538.87, 13.225, None),
    (2040.815, 45.347, 1.7859),
    (-159.042, 0.694, None),  # 10
    (-653.061, 7.918, 1.84666),
    (170.403, 14.245, None),
    (-648.583, 3.796, 1.84666),
    (159.277, 37.061, 1.7725),
    (-157.998, 0.408, None),  # 15
    (304.632, 20.939, 1.83481),
    (-432.117, 151.051, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4025168A/example-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_a"] = focal_length(build(ROWS[0:6]))
out["f_b"] = focal_length(build(ROWS[0:12]))
print(json.dumps(out))
