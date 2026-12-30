"""Copying lens, 5 elements, 87.519 mm, f/7. Optiland 0.7.1.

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

POSITIONS = {  # d2, d8, d10
    1: (2.0, 2.0, 161.718582),
    2: (5.717, 5.717, 114.653753),
}


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-42.568, 4.892, 1.7847),  # 1
        (-68.855, d2, None),
        (17.101, 5.761, 1.803),
        (14.182, 4.508, None),
        (31.588, 2.415, 1.48749),  # 5
        (-31.588, 4.508, None),
        (-14.182, 5.761, 1.803),
        (-17.101, d8, None),
        (69.433, 4.711, 1.7847),
        (42.626, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735496A/example-9")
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
