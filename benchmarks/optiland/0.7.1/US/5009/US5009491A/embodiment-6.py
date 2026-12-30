"""Zoom lens, 11 elements, 9.25 to 26.5 mm, f/1.54 to 2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d8, d21
    1: (34.562, 0.581, 0.2682827),
    2: (15.976, 7.387, 0.2681791),
    3: (3.0, 21.0, 0.2677293),
}


def rows(d3, d8, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-131.37, 1.3, 1.691),  # 1
        (12.85, 3.4, 1.80518),
        (24.139, d3, None),
        (-596.527, 1.0, 1.80518),
        (19.945, 3.4, 1.691),  # 5
        (-46.646, 0.1, None),
        (26.132, 2.7, 1.691),
        (-76.798, d8, None),
        (INF, 5.0, 1.5168),
        (INF, 1.0, None),  # 10
        (INF, 1.4, None),
        (7.06, 2.2, 1.805),
        (9.792, 1.0, None),
        (60.516, 1.8, 1.7569),
        (6.071, 2.3, None),  # 15
        (-18.438, 1.4, 1.6935),
        (-13.658, 0.1, None),
        (13.636, 2.6, 1.6935),
        (-31.908, 2.0, None),
        (INF, 8.5, 1.45851),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-6")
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
