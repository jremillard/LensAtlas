"""Zoom lens, 15 elements, 36 to 130 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d28
    1: (1.5, 20.19, 10.56, 47.22287),
    2: (17.26, 7.36, 4.91, 65.63027),
    3: (23.51, 0.8, 3.92, 73.2032),
}


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (154.8968, 2.3, 1.80518),  # 1
        (45.3135, 7.1001, 1.54771),
        (-381.2565, 0.1, None),
        (46.6902, 4.5998, 1.788),
        (363.8236, d5, None),  # 5
        (-693.0691, 1.1, 1.72916),
        (18.0061, 4.7005, None),
        (-330.8092, 1.1, 1.7725),
        (25.9091, 3.39, 1.80518),
        (574.5947, 1.5302, None),  # 10
        (-43.2765, 1.0, 1.72916),
        (185.5786, 0.1, None),
        (36.8904, 1.89, 1.84666),
        (70.9466, d14, None),
        (38.3037, 4.3, 1.55963),  # 15
        (-42.3613, 0.1, None),
        (41.0704, 3.0405, 1.53172),
        (-487.5034, 2.1065, None),
        (-36.8331, 1.4188, 1.80518),
        (482.0025, d20, None),  # 20
        (36.8102, 8.336, 1.55963),
        (-36.2265, 5.0639, None),
        (-24.6299, 1.0, 1.8044),
        (41.1204, 2.4, None),
        (-208.0241, 3.2891, 1.57501),  # 25
        (-29.3027, 0.1, None),
        (71.3475, 3.4825, 1.51633),
        (-74.518, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4708443A/embodiment-2")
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
