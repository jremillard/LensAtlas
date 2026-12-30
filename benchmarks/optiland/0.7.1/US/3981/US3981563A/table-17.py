"""Camera lens, 10 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.5589, 0.185, 1.72),  # 1
    (7.0118, 0.0039, None),
    (2.0037, 0.0976, 1.6388),
    (0.5842, 0.2844, None),
    (1.838, 0.06, 1.60311),  # 5
    (0.859, 0.1088, None),
    (39.2124, 0.2375, 1.68893),
    (-5.7157, 0.005, None),
    (1.1156, 0.0638, 1.7495),
    (0.5684, 0.1134, None),  # 10
    (0.8307, 0.3934, 1.66998),
    (-2.251, 0.1465, None),
    (-34.9996, 0.1692, 1.62004),
    (-0.9833, 0.0678, 1.80518),
    (1.68, 0.0569, None),  # 15
    (-10.4578, 0.139, 1.62135),
    (-0.7438, 0.0039, None),
    (-5.5062, 0.1006, 1.6388),
    (-1.308, 1.75, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3981563A/table-17")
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
