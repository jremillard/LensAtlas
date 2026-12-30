"""Telephoto lens, 7 elements, 292.38 mm, f/5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (99.78, 8.05, 1.48749),  # 1
    (-254.587, 0.5, None),
    (71.7, 7.9, 1.497),
    (-5402.519, 1.08, None),
    (-330.0, 3.1, 1.66998),  # 5
    (93.5, 28.49, None),
    (2009.993, 2.6, 1.65412),
    (56.177, 8.63, None),
    (66.838, 3.8, 1.80518),
    (120.6, 24.96, None),  # 10
    (INF, 1.5, None),
    (2264.952, 4.4, 1.61772),
    (-82.5, 37.02, None),
    (-60.633, 2.3, 1.83481),
    (-148.0, 117.648853, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580568B2/embodiment-3")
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
