"""Camera lens, 5 elements, 19.8 to 24.197 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.99  # no value depends on it

POSITIONS = {  # d4, d9
    1: (3.45, 25.79367),
    2: (5.09, 24.31773),
    3: (2.11, 27.26747),
}


def rows(d4, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (INF, 9.26, None),  # 1
        (-13.703, 3.24, 1.48749),
        (13.703, 2.5, 1.8061),
        (25.201, d4, None),
        (INF, 3.0, 1.7725),  # 5
        (-21.275, 0.2, None),
        (24.055, 4.94, 1.72916),
        (-14.353, 1.7, 1.84666),
        (-79.774, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6898022B2/example-1")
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
