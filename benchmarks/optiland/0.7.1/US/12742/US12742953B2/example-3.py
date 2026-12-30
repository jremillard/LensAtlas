"""Zoom lens, 19 elements, 158.88 to 600 mm, f/5.89 to 9.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d33
    1: (37.49, 55.5, 38.497207),
    2: (93.34, 29.4, 69.493905),
    3: (152.29, 2.0, 91.995283),
}


def rows(d5, d14, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (239.499, 6.41, 1.48749),  # 1
        (-682.613, 39.2, None),
        (383.309, 6.65, 1.497),
        (-198.255, 2.0, 1.6134),
        (606.142, d5, None),  # 5
        (348.709, 2.47, 1.72322),
        (-138.862, 0.0, None),
        (-138.862, 1.5, 1.7832),
        (-529.645, 1.77, None),
        (342.121, 1.0, 1.83481),  # 10
        (86.145, 3.07, None),
        (-77.314, 1.4, 1.7725),
        (76.558, 2.92, 1.83899),
        (-2475.163, d14, None),
        (45.295, 8.27, 1.497),  # 15
        (-85.968, 0.55, None),
        (187.609, 1.35, 1.7725),
        (25.519, 6.17, 1.54072),
        (244.166, 0.45, None),
        (67.987, 7.13, 1.51823),  # 20
        (-31.867, 1.3, 1.7725),
        (786.113, 20.13, None),
        (INF, 18.06, None),
        (144.798, 1.3, 2.00069),
        (51.669, 5.42, 1.6134),  # 25
        (-55.655, 17.46, None),
        (-69.421, 2.01, 1.51742),
        (-39.772, 10.0, None),
        (-35.157, 0.9, 1.59522),
        (-1176.924, 26.96, None),  # 30
        (-38.517, 1.3, 1.497),
        (48.58, 3.66, 1.72047),
        (-489.785, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12742953B2/example-3")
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
