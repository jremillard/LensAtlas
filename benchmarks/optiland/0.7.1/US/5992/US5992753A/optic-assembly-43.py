"""Lens for a bar code reader, 4 elements, 8 mm, f/9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it
DISTANCE = 140.0  # of the object

ROWS = [  # radius, thickness, index
    (-10.093, 0.529, 1.6727),  # 1
    (3.635, 0.609, None),
    (6.995, 2.389, 1.8554),
    (-5.834, 1.714, None),
    (INF, 2.114, None),  # 5
    (-25.116, 0.599, 1.78472),
    (5.834, 0.366, None),
    (13.499, 2.482, 1.6405),
    (-4.325, 7.27, None),
    (INF, 0.6, 1.51289),  # 10
    (INF, 1.31, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5992753A/optic-assembly-43")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
