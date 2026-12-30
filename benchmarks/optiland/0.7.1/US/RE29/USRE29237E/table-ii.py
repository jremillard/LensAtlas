"""Super-8 zoom lens with afocal front part, 11 elements, 0.606 to 1.581 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.03  # no value depends on it

POSITIONS = {  # d6, d11, d21
    1: (0.0401, 0.7823, 0.5807),
    2: (0.4676, 0.5195, 0.5807),
    3: (0.7321, 0.0953, 0.5807),
}


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (4.661, 0.07, 1.805),  # 1
        (1.423, 0.05, None),
        (1.567, 0.25, 1.604),
        (-25.437, 0.01, None),
        (1.427, 0.25, 1.624),  # 5
        (-25.437, d6, None),
        (64.139, 0.06, 1.717),
        (0.646, 0.14, None),
        (-1.254, 0.05, 1.622),
        (0.71, 0.14, 1.755),  # 10
        (INF, d11, None),
        (1.967, 0.1, 1.623),
        (-4.076, 0.5, None),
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
    lens = Optic("USRE29237E/table-ii")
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
