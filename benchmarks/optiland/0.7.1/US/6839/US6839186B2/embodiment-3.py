"""Camera lens, 7 elements, 99.2 mm. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (54.632, 10.65, 1.517),  # 1
    (201.86, 0.46, None),
    (51.685, 9.65, 1.517),
    (165.13, 0.46, None),
    (38.682, 3.24, 1.785),  # 5
    (28.037, 10.65, 1.623),
    (53.545, 4.02, None),
    (262.46, 2.78, 1.762),
    (24.065, 53.69, None),
    (20.144, 8.12, 1.72),  # 10
    (-74.321, 3.24, 1.648),
    (30.127, 2.31, None),
    (INF, 5.05, 1.487),
    (INF, 6.052759, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6839186B2/embodiment-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
