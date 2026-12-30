"""Zoom lens, 6 elements, 9 to 18.02 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d6, d13
    1: (30.753, 1.0, 14.911698),
    2: (17.651, 7.868, 14.911493),
    3: (11.143, 14.699, 14.911272),
}


def rows(d4, d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (37.4933, 1.1891, 1.691),  # 1
        (12.669, 1.0482, None),
        (12.0453, 3.0349, 1.5927),
        (12.5661, d4, None),
        (25.9191, 1.9969, 1.72916),  # 5
        (-46.7549, d6, None),
        (INF, 2.3623, None),
        (19.7612, 1.7501, 1.7725),
        (-53.1539, 0.6564, None),
        (-10.1149, 1.0, 1.78472),  # 10
        (13.5657, 1.3194, None),
        (47.9899, 2.0438, 1.8061),
        (-9.1562, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-8")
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
