"""Zoom lens, 20 elements, 4.15 to 8.3 mm, f/2.1 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.21  # no value depends on it

POSITIONS = {  # d10, d16, d25, d27, d33
    1: (24.8, 1.0, 1.77, 3.2, 2.224562),
    2: (3.37, 3.55, 20.66, 3.2, 2.203639),
}


def rows(d10, d16, d25, d27, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (38.689, 4.29, 1.72151),  # 1
        (255.382, 0.2, None),
        (21.848, 0.7, 1.883),
        (8.918, 3.63, None),
        (-305.287, 1.2, 1.7859),  # 5
        (12.598, 43.0, None),
        (INF, 6.2, None),
        (-55.286, 1.91, 1.834),
        (-19.101, 0.9, 1.48749),
        (72.501, d10, None),  # 10
        (-16.092, 1.53, 1.51742),
        (-18.204, 0.2, None),
        (-1132.196, 2.17, 1.51633),
        (-67.789, 0.1, None),
        (58.916, 2.71, 1.60311),  # 15
        (-272.267, d16, None),
        (25.146, 6.14, 1.497),
        (-59.634, 1.8, 1.52249),
        (45.773, 0.18, None),
        (21.957, 4.09, 1.497),  # 20
        (-249.783, 3.19, None),
        (46.875, 1.0, 1.834),
        (10.913, 5.69, 1.48749),
        (-15.645, 0.9, 1.834),
        (-151.415, d25, None),  # 25
        (276.664, 1.48, 1.48749),
        (-67.128, d27, None),
        (INF, 0.81, 1.55),
        (INF, 1.6, 1.52),
        (INF, 0.57, 1.55),  # 30
        (INF, 20.0, 1.58913),
        (INF, 0.8, 1.51633),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6922285B2/example-1")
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
