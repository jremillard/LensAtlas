"""Zoom lens, 13 elements, 82.6 to 234 mm, f/4.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d20, d25
    1: (3.3, 2.5, 29.529, 17.734, 29.181176),
    2: (25.514, 4.0, 12.908, 8.31, 53.730586),
    3: (41.021, 7.5, 1.306, 0.874, 69.269066),
}


def rows(d5, d9, d13, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (61.148, 1.7, 1.61293),  # 1
        (34.001, 7.5, 1.4931),
        (-253.109, 0.1, None),
        (60.899, 4.2, 1.4931),
        (95.792, d5, None),  # 5
        (-85.359, 1.83, 1.713),
        (26.983, 1.0, None),
        (22.823, 1.215, 1.51728),
        (40.3, d9, None),
        (35.792, 1.215, 1.51728),  # 10
        (21.684, 1.0, None),
        (29.241, 2.75, 1.67339),
        (217.96, d13, None),
        (INF, 1.38, None),
        (55.422, 1.3, 1.84666),  # 15
        (27.905, 2.46, None),
        (47.314, 2.84, 1.5168),
        (-83.181, 0.4, None),
        (34.948, 4.55, 1.5168),
        (-47.39, d20, None),  # 20
        (198.738, 1.08, 1.713),
        (24.489, 1.54, None),
        (-114.315, 3.48, 1.67339),
        (-17.995, 1.13, 1.7545),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6266189B1/embodiment-4")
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
