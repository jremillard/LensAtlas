"""Projection zoom lens, 16 elements, 86.563 to 143.771 mm, f/2.498 to 2.512. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d33
    1: (2.0, 43.888, 20.426),
    2: (24.86, 15.395, 26.06),
    3: (36.609, 2.549, 27.157),
}


def rows(d6, d16, d33):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (276.904, 2.9, 1.5927),  # 1
        (100.265, 4.039, None),
        (220.471, 4.496, 1.497),
        (1896.404, 0.2, None),
        (90.627, 9.778, 1.497),  # 5
        (-688.185, d6, None),
        (95.825, 6.4, 1.5927),
        (1719.42, 14.879, None),
        (994.923, 2.0, 1.48749),
        (56.692, 4.753, None),  # 10
        (-117.05, 2.0, 1.48749),
        (54.436, 5.268, None),
        (-81.01, 2.0, 1.48749),
        (408.826, 4.449, None),
        (107.458, 6.741, 1.618),  # 15
        (4116.797, d16, None),
        (INF, 13.647, None),
        (184.893, 11.0, 1.59282),
        (-162.609, 2.087, None),
        (-83.078, 2.2, 1.673),  # 20
        (-139.302, 29.616, None),
        (56.238, 11.133, 1.497),
        (-193.121, 11.203, None),
        (-277.929, 2.2, 1.7433),
        (64.25, 3.068, None),  # 25
        (128.551, 7.638, 1.59282),
        (-101.362, 13.213, None),
        (-44.273, 2.2, 1.51823),
        (73.02, 1.996, None),
        (85.36, 13.792, 1.497),  # 30
        (-66.051, 0.2, None),
        (90.527, 9.276, 1.59282),
        (-897.559, d33, None),
        (INF, 95.0, 1.5168),
        (INF, 3.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12007539B2/example-3")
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
