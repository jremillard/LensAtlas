"""Endoscope objective with zoom, 11 elements, 1.87 to 2.46 mm, f/8.4 to 17.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.094  # no value depends on it

POSITIONS = {  # d14, d17, d27
    1: (0.3, 3.08339, -0.0818),
    2: (3.08339, 0.3, -0.0321),
}


def rows(d14, d17, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (INF, 0.4, 1.883),  # 1
        (0.8962, 0.5558, None),
        (INF, 0.62, 1.51633),
        (INF, 0.03, None),
        (INF, 0.4, 1.51633),  # 5
        (INF, 0.05, None),
        (1.748, 0.6384, 1.85026),
        (1.1023, 1.3177, 1.51633),
        (-2.2516, 0.05, None),
        (5.0089, 0.2999, 1.816),  # 10
        (1.7427, 0.9, 1.51633),
        (-4.2864, 0.05, None),
        (6.178, 0.5, 1.51633),
        (20.6106, d14, None),
        (INF, 0.1, None),  # 15
        (-4.7731, 0.3, 1.883),
        (2.2863, d17, None),
        (8.4983, 0.9, 1.54072),
        (-4.1683, 0.05, None),
        (5.0624, 0.8, 1.51633),  # 20
        (26.561, 0.05, None),
        (2.8523, 1.7156, 1.51633),
        (-4.2658, 0.458, 1.84666),
        (3.6816, 3.1035, None),
        (INF, 2.0, 1.51633),  # 25
        (INF, 0.7, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-4")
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
print(json.dumps(out))
