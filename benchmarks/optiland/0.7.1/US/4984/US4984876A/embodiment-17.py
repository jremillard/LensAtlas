"""Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.52 to 1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (8.663, 2.6, 1.6, 2.0, 0.2546786),
    2: (4.533, 6.73, 1.498, 2.102, 0.2543881),
    3: (1.0, 10.263, 1.718, 1.882, 0.254177),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (21.865, 1.2, 1.84666),  # 1
        (15.309, 1.2, None),
        (18.469, 4.6, 1.713),
        (-87.899, d4, None),
        (-96.202, 0.9, 1.713),  # 5
        (7.61, 1.8, None),
        (7.573, 2.3, 1.84666),
        (8.174, d8, None),
        (INF, d9, None),
        (9.203, 3.2, 1.7725),  # 10
        (-30.213, 2.0, None),
        (-9.498, 2.9, 1.84666),
        (11.899, 0.9, None),
        (155.257, 3.4, 1.7725),
        (-10.43, 0.1, None),  # 15
        (11.492, 4.2, 1.7725),
        (-188.336, d17, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-17")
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
