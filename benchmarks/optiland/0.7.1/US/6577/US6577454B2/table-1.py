"""Folded night vision objective, 40 degrees, F/1.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.8  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (23.50276, 3.2, 1.867922),  # 1
    (INF, 2.4, None),
    (-72.543, 1.8, 1.690253),
    (15.265, 2.555, None),
    (INF, 1.0, None),  # 5
    (INF, 10.0, 1.510776),
    (INF, 10.0, 1.510776),
    (INF, 1.0, None),
    (28.7, 2.0, 1.521206),
    (30.88, 4.0, 1.867922),  # 10
    (-69.0, 0.1, None),
    (40.212, 7.5, 1.61286),
    (-20.0, 2.0, 1.785057),
    (57.8, 1.0, None),
    (57.8, 6.0, 1.867922),  # 15
    (-57.8, 6.172842, None),
    (-15.35, 2.0, 1.785057),
    (-75.44608, 1.522691, None),
    (INF, 3.81, 1.480236),
    (INF, 0.025394, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577454B2/table-1")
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
