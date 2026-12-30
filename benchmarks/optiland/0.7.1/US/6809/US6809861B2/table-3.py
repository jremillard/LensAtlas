"""End lens of the illumination of a stereo microscope, 75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.48  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 11.0, 1.52236),
    (INF, 11.0, 1.52236),
    (INF, 1.0, None),
    (INF, 5.0, None),  # 5
    (-267.205, 6.5, 1.60711),
    (30.132, 9.6, None),
    (-185.589, 3.5, 1.52236),
    (-37.565, 6.2, None),
    (-530.378, 5.5, 1.52236),  # 10
    (-31.387, 0.0, None),
    (INF, 0.0, None),
    (INF, 8.0, None),
    (INF, 10.0, 1.52236),
    (INF, 10.0, None),  # 15
    (INF, 15.0, 1.52236),
    (INF, 68.444596, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809861B2/table-3")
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
