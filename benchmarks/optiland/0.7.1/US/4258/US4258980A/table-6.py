"""Camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d16
    1: (0.201, 1.594874),
    2: (0.18, 1.69694),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (2.153, 0.203, 1.487),  # 1
        (17.462, 0.004, None),
        (1.481, 0.082, 1.697),
        (0.52, 0.368, None),
        (1.513, 0.061, 1.487),  # 5
        (0.547, 0.163, None),
        (1.231, 0.225, 1.753),
        (-7.445, d8, None),
        (INF, 0.225, 1.669),
        (-0.758, 0.065, None),  # 10
        (-0.877, 0.174, 1.805),
        (2.056, 0.057, None),
        (-6.073, 0.169, 1.607),
        (-0.836, 0.004, None),
        (4.717, 0.154, 1.64),  # 15
        (-1.71, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4258980A/table-6")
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
