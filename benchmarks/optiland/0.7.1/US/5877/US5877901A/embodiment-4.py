"""Zoom lens, 10 elements, 1.92 to 3.11 mm, f/1.5 to 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.096  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (18.97, 1.9, 0.001465),
    2: (11.94, 4.22, 0.002271),
    3: (6.34, 7.22, 0.001952),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (98.123, 1.0, 1.7725),  # 1
        (8.995, 10.35, None),
        (-12.239, 1.93, 1.804),
        (9.073, 7.06, 1.74077),
        (-22.851, d5, None),  # 5
        (-34.24, 7.6, 1.70154),
        (-9.969, 1.21, 1.84666),
        (-17.364, 0.1, None),
        (21.921, 2.51, 1.7725),
        (-374.823, d10, None),  # 10
        (INF, 0.5, 1.51633),
        (INF, 1.9, None),
        (-15.278, 2.7, 1.84666),
        (10.546, 3.8, 1.64769),
        (-47.414, 0.1, None),  # 15
        (24.119, 4.72, 1.6968),
        (-18.574, 0.1, None),
        (10.045, 3.01, 1.7725),
        (19.703, 5.36, None),
        (INF, 3.5, 1.49782),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5877901A/embodiment-4")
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
