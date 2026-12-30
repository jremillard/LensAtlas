"""Zoom lens, 15 elements, 18.424 to 28.256 mm, f/3.45 to 5.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d7, d11, d18, d28
    1: (0.897, 0.75, 2.509, 5.263, 7.748762),
    2: (2.157, 1.5, 0.5, 5.263, 7.748583),
    3: (0.655, 0.75, 7.414, 0.6, 7.748908),
    4: (1.915, 1.5, 5.405, 0.6, 7.748512),
}


def rows(d5, d7, d11, d18, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (INF, 0.3, None),  # 1
        (INF, 1.0, 1.51633),
        (INF, 3.5, None),
        (INF, 1.0, 1.51633),
        (INF, d5, None),  # 5
        (23.9554, 1.9496, 1.51633),
        (-17.648, d7, None),
        (-9.8618, 1.5, 1.57845),
        (14.7709, 3.224, None),
        (53.2658, 3.0, 1.58913),  # 10
        (-11.0619, d11, None),
        (INF, 5.3631, 1.54869),
        (INF, 0.4, None),
        (INF, 1.1, 1.84666),
        (-18.0, 0.5, 1.816),  # 15
        (20.4345, 1.5, None),
        (-20.6834, 1.0, 1.816),
        (262.0301, d18, None),
        (INF, 2.0, 1.72916),
        (-22.4171, 0.24, None),  # 20
        (25.2778, 4.0, 1.6968),
        (-12.2403, 1.0, 1.69895),
        (-130.2862, 0.24, None),
        (16.2935, 3.5404, 1.72916),
        (INF, 1.164, 1.863),  # 25
        (24.3054, 2.244, None),
        (INF, 8.9583, 1.54869),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5007719A/embodiment-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
