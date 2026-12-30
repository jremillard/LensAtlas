"""Camera lens, 7 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (46.7761, 9.0, 1.58913),  # 1
    (1158.7859, 0.25, None),
    (44.3752, 15.792, 1.5168),
    (68.2001, 3.5, None),
    (-133.809, 3.0, 1.76182),  # 5
    (34.2235, 19.215, None),
    (79.8431, 5.777, 1.72342),
    (-45.803, 3.341, None),
    (-40.1509, 2.7, 1.64769),
    (-98.8379, 1.0, None),  # 10
    (116.9509, 3.5, 1.74077),
    (-67.5594, 2.869, None),
    (-55.5673, 1.6, 1.78472),
    (132.8154, 40.497, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3942875A/table-4")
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
out["f_corr"] = focal_length(build(ROWS[10:14]))
print(json.dumps(out))
