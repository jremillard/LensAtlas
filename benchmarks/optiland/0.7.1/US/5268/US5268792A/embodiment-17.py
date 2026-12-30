"""Compact zoom lens for 35 mm film, f = 38.8 to 61.6 mm. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7
    1: (26.462, 17.149),
    2: (16.958, 16.107),
    3: (10.48, 15.429),
}


def rows(d2, d7):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-66.552, 2.0, 1.48914),  # 1
        (59.653, d2, None),
        (15.733, 5.0, 1.51978),
        (-12.148, 1.0, 1.70444),
        (-35.063, 1.809, None),  # 5
        (INF, 2.614, None),
        (INF, d7, None),
        (-9.251, 1.9, 1.48914),
        (-16.393, 18.83314, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268792A/embodiment-17")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[3])
lens = build(table)
out["image_3"] = focus(lens)
print(json.dumps(out))
