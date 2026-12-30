"""Camera lens, 7 elements, 36.26 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (25.38, 3.57, 1.7725),  # 1
    (-190.39, 1.56, None),
    (-31.41, 1.38, 1.62588),
    (28.56, 1.57, None),
    (-31.46, 3.28, 1.7725),  # 5
    (-19.66, 1.77, None),
    (INF, 2.48, None),
    (32.99, 2.48, 1.834),
    (-22.97, 1.57, 1.59551),
    (-74.32, 1.0, None),  # 10
    (-17.24, 1.46, 1.72825),
    (44.46, 1.47, None),
    (-30.64, 3.86, 1.7725),
    (-14.44, 26.50442, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4830474A/example-5")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_front"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
