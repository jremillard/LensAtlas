"""Zoom lens, 9 elements, 1 to 2.16 mm, f/1.5 to 1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d6, d19
    1: (3.852, 1.916, 1.447536),
    2: (0.763, 0.514, 2.850394),
}


def rows(d5, d6, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (9.921, 0.278, 1.834),  # 1
        (1.98, 1.333, None),
        (-4.847, 0.25, 1.48749),
        (3.208, 0.767, 1.84666),
        (18.836, d5, None),  # 5
        (INF, d6, None),
        (9.439, 0.461, 1.713),
        (-6.869, 0.028, None),
        (5.39, 0.542, 1.8061),
        (-20.029, 0.292, None),  # 10
        (-3.736, 0.25, 1.80518),
        (11.094, 0.789, None),
        (21.438, 0.547, 1.801),
        (-4.219, 0.028, None),
        (3.303, 0.25, 1.84666),  # 15
        (1.678, 1.17, 1.497),
        (-79.926, 0.0, None),
        (INF, 0.972, 1.49782),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6683730B2/embodiment-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
