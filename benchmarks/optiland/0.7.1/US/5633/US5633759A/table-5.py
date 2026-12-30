"""Zoom lens, 12 elements, 102.6 to 391.4 mm, f/4.6 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d17, d22
    1: (3.8, 49.121, 27.638, 37.157188),
    2: (38.346, 25.332, 16.88, 66.600941),
    3: (75.758, 3.801, 0.999, 104.358686),
}


def rows(d5, d9, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (169.174, 2.5, 1.85),  # 1
        (80.693, 7.8, 1.4931),
        (-272.468, 0.2, None),
        (76.426, 5.7, 1.48749),
        (553.897, d5, None),  # 5
        (-90.962, 1.4, 1.8042),
        (47.05, 3.4, None),
        (53.036, 2.7, 1.74),
        (-297.497, d9, None),
        (-246.833, 1.5, 1.84666),  # 10
        (45.971, 2.7, None),
        (170.154, 2.7, 1.5927),
        (-75.384, 1.4, None),
        (80.001, 2.7, 1.5168),
        (-141.281, 0.1, None),  # 15
        (46.799, 4.5, 1.48749),
        (-58.861, d17, None),
        (198.793, 1.2, 1.8042),
        (31.12, 3.3, None),
        (-222.323, 4.3, 1.67339),  # 20
        (-21.349, 1.2, 1.6968),
        (298.186, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633759A/table-5")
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
