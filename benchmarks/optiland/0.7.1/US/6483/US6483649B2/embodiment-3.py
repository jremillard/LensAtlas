"""Zoom lens, 11 elements, 102.42 to 290.07 mm, f/5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d21
    1: (12.204, 21.654, 48.492297),
    2: (35.84, 14.488, 54.387946),
    3: (55.25, 1.9, 66.451913),
}


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (139.347, 5.197, 1.58913),  # 1
        (-478.578, 0.15, None),
        (83.061, 1.9, 1.80518),
        (54.464, 0.07, None),
        (54.468, 6.7, 1.48749),  # 5
        (210.447, d6, None),
        (1178.073, 1.4, 1.757),
        (18.519, 5.156, 1.80518),
        (54.712, 2.874, None),
        (-53.204, 1.3, 1.816),  # 10
        (199.76, d11, None),
        (INF, 0.7, None),
        (87.934, 3.808, 1.6516),
        (-71.389, 0.1, None),
        (36.318, 5.74, 1.48749),  # 15
        (-52.914, 1.3, 1.84666),
        (-1241.163, 45.164, None),
        (72.009, 2.412, 1.78472),
        (-341.737, 5.289, None),
        (-31.146, 1.2, 1.804),  # 20
        (-186.19, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483649B2/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
