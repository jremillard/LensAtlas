"""Zoom lens, 13 elements, 28.8 to 194 mm, f/4.1 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21, d27
    1: (57.32, 0.72, 10.33, 7.052645),
    2: (13.75, 5.24, 1.25, 45.326948),
    3: (1.09, 1.0, 4.29, 97.001152),
}


def rows(d4, d15, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (1102.99, 1.8, 1.7725),  # 1
        (29.12, 3.98, None),
        (30.24, 5.5, 1.68893),
        (50.89, d4, None),
        (54.35, 2.96, 1.497),  # 5
        (-267.62, 0.09, None),
        (26.69, 4.0, 1.48749),
        (63.4, 0.09, None),
        (18.39, 4.72, 1.48749),
        (48.06, 3.3, None),  # 10
        (INF, 2.52, None),
        (-703.3, 1.26, 1.834),
        (16.78, 1.18, None),
        (24.12, 2.83, 1.48749),
        (-123.77, d15, None),  # 15
        (49.06, 2.5, 1.53172),
        (-61.27, 0.07, None),
        (-107.95, 2.03, 1.7859),
        (59.74, 0.32, None),
        (111.87, 1.97, 1.56732),  # 20
        (-621.42, d21, None),
        (45.3, 3.86, 1.68893),
        (-105.41, 1.31, None),
        (-40.69, 1.34, 1.71299),
        (-127.98, 3.7, None),  # 25
        (-21.73, 1.67, 1.6968),
        (-135.01, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5111338A/example-4")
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
