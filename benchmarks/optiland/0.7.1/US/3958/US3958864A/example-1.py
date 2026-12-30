"""Camera lens, 8 elements, 1 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.285, 0.0671, 1.623),  # 1
    (0.8402, 0.4104, None),
    (-3.5873, 0.4216, 1.697),
    (-2.0361, 0.0825, None),
    (0.8705, 0.0608, 1.744),  # 5
    (0.6098, 0.32, None),
    (1.0472, 0.4897, 1.744),
    (-1.7786, 0.205, 1.6227),
    (-1.2905, 0.18245, None),
    (-1.0304, 0.0417, 1.8467),  # 10
    (1.4005, 0.0744, None),
    (-1.7081, 0.1713, 1.7308),
    (-0.8482, 0.00355, None),
    (4.4726, 0.1295, 1.729),
    (-1.384946, 1.2587, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-1")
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
