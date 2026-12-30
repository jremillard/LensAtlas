"""Zoom lens, 13 elements, 1 to 12.64 mm, f/1.85 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d20, d27
    1: (0.17, 4.48, 1.73, 0.9076826),
    2: (2.69, 1.44, 0.95, 2.230232),
    3: (4.37, 0.28, 1.92, 0.7837196),
}


def rows(d7, d13, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-22.354, 0.26, 1.84666),  # 1
        (5.376, 1.23, 1.51742),
        (-12.734, 0.04, None),
        (15.398, 0.65, 1.60342),
        (-18.466, 0.04, None),  # 5
        (4.777, 0.87, 1.60342),
        (-977.699, d7, None),
        (6.447, 0.17, 1.7725),
        (1.112, 0.62, None),
        (-2.134, 0.15, 1.6968),  # 10
        (2.771, 0.04, None),
        (2.435, 0.44, 1.84666),
        (-16.915, d13, None),
        (INF, 0.33, None),
        (5.693, 0.65, 1.63854),  # 15
        (-5.861, 0.03, None),
        (3.664, 0.7, 1.56732),
        (-41.762, 0.13, None),
        (-4.724, 0.17, 1.69895),
        (6.276, d20, None),  # 20
        (3.722, 0.17, 1.84666),
        (1.871, 0.85, 1.51633),
        (-5.448, 0.03, None),
        (6.399, 0.54, 1.51633),
        (-9.08, 1.09, None),  # 25
        (INF, 1.09, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-10")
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
