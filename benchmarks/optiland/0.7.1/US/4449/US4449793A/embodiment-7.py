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
    (431.34, 12.02, 1.6968),  # 1
    (1865.48, 0.49, None),
    (103.89, 4.51, 1.4875),
    (48.92, 20.03, None),
    (147.38, 4.51, 1.5038),  # 5
    (48.28, 30.05, None),
    (158.12, 39.26, 1.7495),
    (-309.2, 17.78, None),
    (557.59, 9.41, 1.7425),
    (-109.17, 1.996, None),  # 10
    (-156.56, 9.52, 1.8052),
    (131.46, 10.004, None),
    (-222.17, 8.01, 1.6),
    (-77.0, 12.99, None),
    (622.16, 9.9, 1.6031),  # 15
    (-155.61, 149.318709, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4449793A/embodiment-7")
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
