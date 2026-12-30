"""Zoom lens, 11 elements, 9.298 to 26.162 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d8, d10, d27
    1: (0.6, 0.501, 17.052, 0.246457),
    2: (9.449, 1.228, 7.475, 0.246409),
    3: (16.82, 0.5, 0.832, 0.246748),
}


def rows(d4, d8, d10, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (24.8856, 1.75, 1.84666),  # 1
        (19.5041, 0.6, None),
        (21.218, 6.3, 1.6968),
        (239.6605, d4, None),
        (40.0102, 0.9, 1.6968),  # 5
        (9.0012, 4.2, None),
        (-20.7938, 1.0, 1.6968),
        (37.9948, d8, None),
        (22.7156, 2.6, 1.84666),
        (-170.0296, d10, None),  # 10
        (INF, 2.5, None),
        (35.9655, 3.0, 1.7725),
        (-25.7842, 0.9, None),
        (-13.8639, 1.2, 1.84666),
        (-25.2115, 3.3702, None),  # 15
        (51.9746, 1.2, 1.84666),
        (24.1331, 1.0, None),
        (56.0279, 1.2, 1.84666),
        (22.8461, 1.2, None),
        (30.1041, 5.6, 1.6968),  # 20
        (-17.6131, 0.15, None),
        (19.6943, 3.0, 1.6968),
        (77.5888, 9.5, None),
        (INF, 5.1, 1.54771),
        (INF, 1.5, None),  # 25
        (INF, 1.3, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-13")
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
