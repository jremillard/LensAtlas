"""Zoom lens, 13 elements, 51.5 to 242.5 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (2.073, 36.245, 14.985, 39.10943),
    2: (17.72, 20.598, 8.21, 61.44763),
    3: (37.918, 0.4, 6.996, 83.46783),
}


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (128.727, 2.5, 1.84666),  # 1
        (68.205, 7.5, 1.48749),
        (-299.373, 0.1, None),
        (69.486, 5.2, 1.5231),
        (INF, d5, None),  # 5
        (-261.031, 1.5, 1.7725),
        (39.5, 5.4, None),
        (-53.505, 1.5, 1.7725),
        (62.712, 2.33, None),
        (61.045, 5.5, 1.78472),  # 10
        (-57.198, 1.5, 1.7725),
        (INF, d12, None),
        (165.028, 3.8, 1.66892),
        (-75.553, 0.1, None),
        (35.272, 7.8, 1.48749),  # 15
        (-62.293, 1.5, 1.74077),
        (79.705, d17, None),
        (34.235, 4.88, 1.48749),
        (97.153, 28.3, None),
        (86.089, 5.39, 1.54072),  # 20
        (-81.16, 3.0, None),
        (-24.571, 1.5, 1.7725),
        (-70.469, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4789226A/embodiment-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
