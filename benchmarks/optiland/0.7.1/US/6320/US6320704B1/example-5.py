"""Camera lens, 6 elements, 100 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (23.515, 8.771, 1.5924),  # 1
    (84.233, 0.0, None),
    (84.233, 3.132, 1.54814),
    (20.095, 2.148, None),
    (55.288, 3.759, 1.62041),  # 5
    (142.34, 8.771, None),
    (-32.324, 5.179, 1.62041),
    (-22.106, 2.147, None),
    (-15.329, 2.005, 1.54814),
    (-67.779, 2.374, None),  # 10
    (-77.719, 7.16, 1.5924),
    (-23.011, 94.46349, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6320704B1/example-5")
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
