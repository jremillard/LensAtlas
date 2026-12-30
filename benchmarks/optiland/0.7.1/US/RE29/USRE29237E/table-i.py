"""Super-8 zoom lens with afocal front part, 11 elements, 0.575 to 1.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.029  # no value depends on it

POSITIONS = {  # d6, d11, d21
    1: (0.0425, 0.9564, 0.59),
    2: (0.6174, 0.6338, 0.59),
    3: (0.9417, 0.0645, 0.59),
}


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (5.308, 0.08, 1.805),  # 1
        (1.75, 0.07, None),
        (2.104, 0.28, 1.603),
        (-25.054, 0.01, None),
        (1.66, 0.28, 1.658),  # 5
        (-30.293, d6, None),
        (7.378, 0.06, 1.658),
        (0.648, 0.14, None),
        (-1.31, 0.06, 1.67),
        (0.8, 0.14, 1.805),  # 10
        (23.022, d11, None),
        (1.767, 0.1, 1.689),
        (-17.389, 0.5, None),
        (0.544, 0.18, 1.713),
        (-5.043, 0.11, None),  # 15
        (-0.985, 0.2, 1.785),
        (0.474, 0.2, None),
        (-2.559, 0.12, 1.641),
        (-0.744, 0.01, None),
        (0.69, 0.17, 1.641),  # 20
        (-4.02, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("USRE29237E/table-i")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
