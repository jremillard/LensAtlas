"""Camera lens, 6 elements, 84.813 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (42.3999, 8.8, 1.76684),  # 1
    (223.2006, 0.2, None),
    (32.605, 7.8, 1.719999),
    (59.9741, 1.6, None),
    (111.1726, 3.2, 1.784702),  # 5
    (21.4904, 8.6, None),
    (INF, 19.1865, None),
    (-24.5559, 2.4, 1.625882),
    (-115.0208, 2.0, None),
    (-71.2481, 5.0, 1.6935),  # 10
    (-29.7539, -1.0, None),
    (INF, 1.2, None),
    (82.8155, 5.0, 1.76684),
    (-140.4708, 38.2936, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781340A/embodiment-1")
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
