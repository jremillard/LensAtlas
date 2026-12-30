"""End lens of the illumination of a stereo microscope, 90 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.48  # um
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 10.0, None),  # 1
    (INF, 0.3, None),
    (45.934, 3.03, 1.60711),
    (22.89, 9.9669, None),
    (INF, 15.0, 1.52236),  # 5
    (INF, 15.0, 1.52236),
    (INF, 10.1469, None),
    (81.341, 3.97, 1.60711),
    (52.686, 8.13, 1.49267),
    (-46.635, 1.0, None),  # 10
    (INF, 20.0, 1.52236),
    (INF, 25.0, 1.52236),
    (INF, 17.37, 1.52236),
    (INF, 93.830971, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809861B2/table-4")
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
