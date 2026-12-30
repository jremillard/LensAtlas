"""Camera lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (398.86, 12.02, 1.6935),  # 1
    (1750.85, 0.49, None),
    (100.36, 4.51, 1.4875),
    (47.43, 20.03, None),
    (139.81, 4.51, 1.5038),  # 5
    (47.9, 30.05, None),
    (173.69, 39.26, 1.762),
    (-481.58, 17.78, None),
    (785.15, 9.41, 1.7425),
    (-114.85, 5.5, None),  # 10
    (-308.31, 9.52, 1.8052),
    (127.72, 6.5, None),
    (-217.14, 8.01, 1.6),
    (-86.31, 13.0, None),
    (1003.75, 9.9, 1.6),  # 15
    (-129.4, 149.098541, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4449793A/embodiment-5")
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
