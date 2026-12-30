"""Zoom lens, 5 elements, 40 to 60 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (14.645, 8.641651),
    2: (0.868, 38.28255),
}


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (14.834, 3.51, 1.762),  # 1
        (424.573, 0.977, None),
        (-41.136, 1.077, 1.68893),
        (12.368, 4.037, None),
        (35.368, 6.52, 1.55963),  # 5
        (-17.933, d6, None),
        (-21.712, 2.086, 1.78472),
        (-17.812, 4.982, None),
        (-17.042, 1.615, 1.70154),
        (-65.698, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682860A/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
