"""Camera lens, 7 elements, 100 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (46.515, 3.96, 1.48749),  # 1
    (29.763, 22.4, None),
    (48.39, 11.84, 1.805),
    (-301.015, 4.99, 1.78472),
    (63.406, 9.9, None),  # 5
    (122.811, 22.0, 1.7725),
    (-35.829, 2.66, 1.58144),
    (127.535, 2.62, None),
    (-318.55, 6.82, 1.7725),
    (-64.166, 13.18, None),  # 10
    (-29.763, 3.96, 1.58144),
    (-53.69, 60.85, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5621575A/embodiment-6")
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
