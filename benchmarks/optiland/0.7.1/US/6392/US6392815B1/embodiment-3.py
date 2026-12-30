"""Zoom lens, 10 elements, 2.27 to 5.92 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.11  # no value depends on it

POSITIONS = {  # d6, d14, d23
    1: (17.05, 1.0, 4.798516),
    2: (1.0, 11.88, 4.800087),
}


def rows(d6, d14, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (31.823, 1.0, 1.73861),  # 1
        (9.23, 5.03, None),
        (-86.332, 1.8, 1.855),
        (-26.924, 0.42, None),
        (-45.018, 1.0, 1.84495),  # 5
        (15.691, d6, None),
        (50.966, 1.86, 1.855),
        (-16.436, 3.08, None),
        (-7.821, 5.0, 1.855),
        (31.267, 0.41, None),  # 10
        (-708.275, 2.22, 1.67877),
        (-11.874, 0.1, None),
        (26.204, 2.84, 1.72636),
        (-15.114, d14, None),
        (INF, 2.0, None),  # 15
        (-9.723, 3.58, 1.855),
        (14.876, 0.26, None),
        (34.62, 2.1, 1.81668),
        (-12.93, 0.25, None),
        (11.47, 2.96, 1.75154),  # 20
        (-22.623, 1.0, None),
        (INF, 3.3, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392815B1/embodiment-3")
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
