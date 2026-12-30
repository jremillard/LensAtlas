"""Camera lens, 7 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.5632, 0.0729, 1.6779),  # 1
    (3.1969, 0.0079, None),
    (0.4264, 0.0533, 1.497),
    (0.8621, 0.0109, None),
    (0.4393, 0.0886, 1.6516),  # 5
    (0.4915, 0.0535, None),
    (1.3747, 0.018, 1.7552),
    (0.2384, 0.2332, None),
    (-0.3427, 0.021, 1.6398),
    (0.8443, 0.082, 1.6968),  # 10
    (-0.4942, 0.0028, None),
    (1.3271, 0.0518, 1.7174),
    (-0.7852, 0.464131, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4435049A/embodiment-1")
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
