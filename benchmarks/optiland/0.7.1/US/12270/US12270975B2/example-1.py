"""Camera lens, 6 elements, 20 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 1.0, None),  # 1
    (INF, 1.1, 1.51872),
    (INF, 0.5, None),
    (7.554, 1.322, 1.7231),
    (7.165, 2.052, 1.62032),  # 5
    (-52.637, 2.455, None),
    (-8.72, 0.683, 1.67764),
    (7.082, 2.704, None),
    (-55.883, 0.683, 1.67764),
    (9.502, 2.869, 1.83945),  # 10
    (-16.791, 3.902, None),
    (22.295, 2.014, 1.73234),
    (-42.42, 3.121, None),
    (INF, 1.0, 1.51872),
    (INF, 4.5, None),  # 15
    (INF, 0.5, 1.51872),
    (INF, 0.894, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12270975B2/example-1")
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
