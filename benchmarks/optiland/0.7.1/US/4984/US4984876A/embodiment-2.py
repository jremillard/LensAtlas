"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (10.929, 2.8, 0.524146),
    2: (6.054, 8.862, 0.519648),
    3: (1.5, 11.788, 0.517919),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.571, 1.3, 1.80518),  # 1
        (18.51, 1.2, None),
        (21.945, 4.6, 1.7725),
        (-131.591, d4, None),
        (-398.359, 1.0, 1.7725),  # 5
        (8.312, 1.7, None),
        (8.645, 2.4, 1.80518),
        (10.669, d8, None),
        (INF, 1.5, None),
        (9.525, 3.2, 1.7725),  # 10
        (-44.793, 2.2, None),
        (-10.396, 3.4, 1.80518),
        (11.678, 0.8, None),
        (83.678, 3.5, 1.7725),
        (-10.533, 0.1, None),  # 15
        (9.889, 3.6, 1.7725),
        (28.07, 2.0, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-2")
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
