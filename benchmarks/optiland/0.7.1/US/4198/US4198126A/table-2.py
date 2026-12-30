"""Zoom lens, 13 elements, 7.5 to 45 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (0.47, 20.9, 2.88, 16.2567),
    2: (21.42, 1.88, 0.95, 16.27639),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (131.24, 1.1, 1.7618),  # 1
        (35.17, 7.3, 1.6775),
        (-171.29, 0.1, None),
        (28.07, 4.3, 1.6583),
        (81.65, d5, None),  # 5
        (38.42, 0.8, 1.6935),
        (11.43, 4.23, None),
        (-26.48, 0.8, 1.6583),
        (13.1, 2.7, 1.8052),
        (59.12, d10, None),  # 10
        (-9.51, 0.8, 1.6935),
        (-92.19, d12, None),
        (-50.96, 1.6, 1.6775),
        (-15.46, 0.1, None),
        (35.6, 1.45, 1.6775),  # 15
        (-55.42, 13.2, None),
        (17.05, 2.02, 1.6968),
        (-843.0, 2.22, None),
        (-24.75, 0.94, 1.7618),
        (18.32, 1.54, None),  # 20
        (77.57, 2.66, 1.6214),
        (-20.07, 0.22, None),
        (17.83, 2.4, 1.6214),
        (-123.72, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198126A/table-2")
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
