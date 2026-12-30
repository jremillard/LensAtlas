"""Zoom lens, 14 elements, 72.48 to 202.43 mm, f/2.86 to 4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d24
    1: (4.14, 38.99, 38.43674),
    2: (10.64, 16.259, 54.2152),
    3: (14.26, 0.85, 65.74348),
}


def rows(d7, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (85.153, 4.5, 1.517),  # 1
        (577.955, 0.1, None),
        (77.955, 9.5, 1.589),
        (-186.3, 2.7, 1.805),
        (293.223, 0.1, None),  # 5
        (91.444, 5.5, 1.517),
        (-1705.019, d7, None),
        (-2183.251, 2.0, 1.773),
        (35.305, 6.795, None),
        (-47.951, 2.0, 1.697),  # 10
        (36.239, 6.0, 1.805),
        (348.673, d12, None),
        (75.843, 4.0, 1.77),
        (-399.249, 0.1, None),
        (51.469, 4.0, 1.653),  # 15
        (322.35, 0.1, None),
        (77.23, 7.4, 1.487),
        (-81.272, 1.8, 1.785),
        (81.349, 29.293, None),
        (46.199, 4.8, 1.497),  # 20
        (-83.668, 9.333, None),
        (-31.364, 1.8, 1.773),
        (551.639, 3.5, 1.785),
        (-113.624, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4758073A/table-8")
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
