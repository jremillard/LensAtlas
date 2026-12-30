"""Endoscope objective, 7 elements, 1 mm, f/5.535. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2254, 1.883),  # 1
    (0.5365, 0.3521, None),
    (1.5395, 0.9225, 1.64769),
    (-0.9365, 0.1056, None),
    (INF, 0.0211, None),  # 5
    (INF, 0.2817, 1.52287),
    (INF, 0.0211, None),
    (INF, 1.0563, 1.52),
    (INF, 0.819, None),
    (1.6405, 1.2622, 1.72916),  # 10
    (-1.6059, 0.6232, 1.84666),
    (INF, 0.2817, 1.52287),
    (INF, 0.04254564, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5444574A/embodiment-3")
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
