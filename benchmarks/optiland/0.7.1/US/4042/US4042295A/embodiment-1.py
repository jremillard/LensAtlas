"""Endoscope objective, 4 elements, 1.465 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.073  # no value depends on it

POSITIONS = {  # d2, d7
    1: (5.36, 3.127941),
    2: (5.157, 3.304565),
    3: (4.859, 3.60078),
}


def rows(d2, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (INF, 0.6, 1.51633),  # 1
        (1.685, d2, None),
        (-7.54, 1.0, 1.6968),
        (-3.2, 0.2, None),
        (3.127, 1.6, 1.62041),  # 5
        (-2.483, 0.55, 1.84666),
        (-8.619, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4042295A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
