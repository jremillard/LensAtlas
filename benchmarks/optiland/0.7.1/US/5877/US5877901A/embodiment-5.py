"""Super wide zoom lens, 11 elements, 2.22 to 3.11 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.11  # no value depends on it

POSITIONS = {  # d7, d21, d23
    1: (18.97, 2.56, -0.001776),
    2: (11.19, 3.23, 0.00559),
    3: (4.7, 4.03, -0.002573),
}


def rows(d7, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (85.09, 1.01, 1.7725),  # 1
        (10.294, 5.7, None),
        (-61.646, 1.73, 1.60311),
        (38.745, 2.91, None),
        (-12.183, 1.93, 1.804),  # 5
        (8.855, 7.06, 1.74077),
        (-19.82, d7, None),
        (292.729, 7.6, 1.70154),
        (-10.773, 1.2, 1.84666),
        (-20.276, 0.1, None),  # 10
        (14.884, 2.51, 1.7725),
        (174.157, 1.9, None),
        (INF, 0.5, 1.51633),
        (INF, 1.9, None),
        (-19.479, 2.7, 1.84666),  # 15
        (7.755, 3.8, 1.64769),
        (-41.543, 0.1, None),
        (54.109, 4.72, 1.6968),
        (-17.172, 0.1, None),
        (12.827, 3.01, 1.7725),  # 20
        (65.826, d21, None),
        (INF, 3.5, 1.49782),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5877901A/embodiment-5")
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
