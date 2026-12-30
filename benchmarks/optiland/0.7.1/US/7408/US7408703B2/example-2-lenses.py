"""All-round camera, middle picture through lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.04  # no value depends on it

ROWS = [  # radius, thickness, index
    (-2.519, 0.6, 1.6727),  # 1
    (-17.248, 0.75, None),
    (25.568, 0.6, 1.72825),
    (2.451, 0.45, None),
    (16.328, 1.13, 1.5168),  # 5
    (-10.878, 5.1, None),
    (9.947, 3.02, 1.56883),
    (-8.364, 1.13, None),
    (INF, 13.82, None),
    (INF, 0.38, None),  # 10
    (-2.662, 2.87, 1.84665),
    (3.76, 1.52, 1.72916),
    (-4.125, 0.08, None),
    (5.822, 0.94, 1.72916),
    (737.67, 0.08, None),  # 15
    (3.017, 1.13, 1.72916),
    (6.441, 0.38, None),
    (INF, 2.0, 1.5168),
    (INF, 1.0488, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7408703B2/example-2-lenses")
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
