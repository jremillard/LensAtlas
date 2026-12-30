"""Panorama lens with two mirrors inside glass, for a 1/2" chip, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.071  # no value depends on it

ROWS = [  # radius, thickness, index
    (18.2, 2.3, 1.883),  # 1
    (INF, 4.1, 1.883),
    (13.029, -4.1, "mirror"),
    (-5.0, -4.28, 1.43875),
    (421.0, 4.28, "mirror"),  # 5
    (-5.0, 4.1, 1.883),
    (13.029, 0.0, None),
    (13.029, 0.36, 1.497),
    (4.48, 1.76, 1.78472),
    (-6.9, 0.16, None),  # 10
    (1.621941, 0.74, 1.755),
    (-3.16, 0.44, 1.80809),
    (2.131, 0.071, None),
    (INF, 1.35, None),
    (-0.804501, 0.48, 1.497),  # 15
    (-1.264, 1.087453, None),
    (INF, 1.0, 1.5168),
    (INF, 0.5, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597520B2/table-2")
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
