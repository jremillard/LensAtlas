"""Macro lens for a television camera, 9 elements, 75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d19
    1: (INF, 3.302, 0.07111043),
    2: (229.12, 33.35, 0.1022668),
}


def rows(d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (36.489, 7.8, 1.692),  # 1
        (125.98, 0.2, None),
        (31.708, 7.8, 1.6223),
        (-718.251, 2.6, 1.6134),
        (17.187, 22.8, None),  # 5
        (-17.887, 2.6, 1.60342),
        (-174.54, 8.0, 1.56907),
        (-22.556, 0.2, None),
        (118.921, 8.0, 1.56907),
        (-60.202, d10, None),  # 10
        (-73.592, 3.0, 1.6134),
        (34.094, 9.75, None),
        (INF, 2.4, 1.6228),
        (-133.779, 1.41, None),
        (55.049, 5.22, 1.6228),  # 15
        (-55.049, 10.74, None),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5331465A/table-I")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
