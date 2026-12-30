"""Wide-angle end part of a holographic pattern projector, 364 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (6.67004, 2.538741, 1.536451),  # 1
    (-7.89432, 0.625322, None),
    (-4.7879, 1.823289, 1.536451),
    (-4.27228, 0.441378, None),
    (-6.36524, 1.8, 1.536451),  # 5
    (12.6492, 3.370817, None),
    (-3.09372, 1.816353, 1.536451),
    (-9.8806, 3.712793, None),
    (-6.28142, 2.0, 1.536451),
    (-11.684, 3.605108, None),  # 10
    (-10.50544, 2.5, 1.523762),
    (-14.7701, 12.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642209A/tail-364nm")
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
