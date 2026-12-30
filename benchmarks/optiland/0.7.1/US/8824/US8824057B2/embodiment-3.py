"""Zoom lens, 22 elements, 51.497 to 145.435 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d20, d24, d41
    1: (2.0, 17.992059, 20.547616, 3.536301, 0.998047),
    2: (14.503164, 13.669391, 12.131952, 3.771468, 0.979068),
    3: (27.006329, 1.996395, 11.179177, 3.894074, 0.955691),
}


def rows(d7, d15, d20, d24, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (118.622, 2.0, 1.71736),  # 1
        (57.821, 6.0, 1.497),
        (180.521, 0.1, None),
        (97.884, 6.15, 1.497),
        (-338.115, 0.1, None),  # 5
        (55.183, 6.82, 1.497),
        (478.347, d7, None),
        (-304.865, 3.43, 1.90366),
        (-58.267, 1.0, 1.7433),
        (30.404, 4.957, None),  # 10
        (-81.311, 1.0, 1.7725),
        (28.677, 4.79, 1.84666),
        (-525.202, 2.049, None),
        (-37.55, 1.0, 1.7725),
        (-343.27, d15, None),  # 15
        (-387.596, 3.0, 1.7725),
        (-61.53, 0.1, None),
        (99.944, 5.71, 1.63854),
        (-38.571, 1.0, 1.84666),
        (-118.474, d20, None),  # 20
        (34.904, 4.87, 1.497),
        (289.289, 0.1, None),
        (49.708, 3.5, 1.7725),
        (65.604, d24, None),
        (INF, 9.0, None),  # 25
        (138.681, 4.21, 1.80518),
        (-39.023, 1.0, 1.6398),
        (58.571, 2.438, None),
        (-112.818, 1.0, 1.70154),
        (33.286, 2.336, None),  # 30
        (63.243, 3.22, 1.54814),
        (-57.822, 0.1, None),
        (49.133, 6.12, 1.497),
        (-20.519, 1.28, 1.84666),
        (100.426, 4.574, None),  # 35
        (52.135, 4.71, 1.84666),
        (-45.334, 0.415, None),
        (-39.974, 1.5, 1.7725),
        (-500.0, 30.545024, None),
        (INF, 2.8, 1.5168),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8824057B2/embodiment-3")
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
