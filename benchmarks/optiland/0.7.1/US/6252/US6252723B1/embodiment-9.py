"""Wide-angle lens, 6 elements, 1.97 to 2.52 mm, f/9.2 to 15.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.098  # no value depends on it

POSITIONS = {  # d10, d12, d18
    1: (0.2, 2.74757, 0.007804),
    2: (2.69967, 0.25, 0.012707),
}


def rows(d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.4, 1.883),  # 1
        (1.0945, 0.8692, None),
        (INF, 0.4, 1.52287),
        (INF, 0.03, None),
        (INF, 0.62, 1.514),  # 5
        (INF, 0.1, None),
        (2.1389, 0.5, 1.883),
        (1.0592, 1.4605, 1.6393),
        (-2.1142, 0.1, None),
        (INF, d10, None),  # 10
        (-59.6121, 0.3, 1.883),
        (3.8932, d12, None),
        (4.3415, 1.5693, 1.7725),
        (-2.1637, 0.281, 1.90135),
        (-7.3937, 3.4307, None),  # 15
        (INF, 1.5, 1.51633),
        (INF, 1.25, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-9")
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
out["ih_1"] = None  # this program cannot calculate it
out["ih_2"] = None  # this program cannot calculate it
print(json.dumps(out))
