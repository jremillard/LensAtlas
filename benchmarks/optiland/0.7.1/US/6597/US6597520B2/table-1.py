"""Panorama lens with two mirrors inside glass, for a 2/3" chip, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.1  # no value depends on it

ROWS = [  # radius, thickness, index
    (15.390623, 2.358848, 1.883),  # 1
    (INF, 4.056893, 1.883),
    (13.481452, -4.056893, "mirror"),
    (-6.072127, -5.822116, 1.43875),
    (309.080513, 5.822116, "mirror"),  # 5
    (-6.072127, 4.056893, 1.883),
    (13.481452, 0.0, None),
    (13.481452, 0.5, 1.497),
    (5.621376, 1.267815, 1.78472),
    (-7.693857, 0.043, None),  # 10
    (1.964969, 1.0, 1.755),
    (-3.523882, 0.39, 1.80809),
    (2.625178, 0.113989, None),
    (INF, 1.760425, None),
    (-0.986432, 1.06735, 1.497),  # 15
    (-1.741826, 1.524088, None),
    (INF, 1.0, 1.5168),
    (INF, 0.5, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597520B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
