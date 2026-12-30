"""Camera lens, 6 elements, 22.239 to 27.222 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d11
    1: (3.99, 6.05, 22.65063),
    2: (2.41, 7.63, 22.56587),
    3: (5.28, 4.76, 22.58142),
}


def rows(d3, d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 5.94, None),  # 1
        (23.118, 2.6, 1.48749),
        (-55.761, d3, None),
        (-11.096, 2.3, 1.80518),
        (-6.486, 1.3, 1.60342),  # 5
        (21.275, d6, None),
        (INF, 3.2, 1.834),
        (-21.479, 0.3, None),
        (19.23, 4.5, 1.7725),
        (-13.947, 1.8, 1.80518),  # 10
        (44.846, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6898022B2/example-2")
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
