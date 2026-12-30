"""Zoom lens, 13 elements, 9.222 to 71.4521 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 37.6773, 5.2629, 4.740373),
    2: (23.1074, 16.0684, 1.768, 8.235153),
    3: (37.6773, 1.5, 5.0442, 4.951865),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (74.2473, 2.0, 1.81264),  # 1
        (45.4905, 7.2894, 1.57098),
        (-2463.4144, 0.1, None),
        (36.7241, 5.1376, 1.57098),
        (86.3143, d5, None),  # 5
        (104.0007, 1.2, 1.62033),
        (10.2555, 5.4554, None),
        (-23.9557, 1.2, 1.58566),
        (37.197, 0.15, None),
        (21.9251, 4.4365, 1.84281),  # 10
        (98.0712, d11, None),
        (INF, 1.0, None),
        (41.5756, 10.0004, 1.4572),
        (-14.411, 1.4264, None),
        (-12.5427, 1.5, 1.68948),  # 15
        (-76.0016, 1.1979, None),
        (30.6349, 8.0033, 1.49845),
        (-37.393, d18, None),
        (39.4855, 5.5018, 1.57098),
        (-30.4322, 5.9407, None),  # 20
        (-15.23, 1.2, 1.68301),
        (-28.1317, 0.9736, None),
        (24.3513, 5.8476, 1.57098),
        (42.3088, 2.0, None),
        (INF, 5.0, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870231A/embodiment-3")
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
