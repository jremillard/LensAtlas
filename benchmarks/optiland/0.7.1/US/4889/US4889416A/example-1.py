"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. Optiland 0.7.1.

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

POSITIONS = {  # d6, d21
    1: (18.598, 14.47977),
    2: (2.715, 20.86336),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (54.288, 1.5, 1.834),  # 1
        (17.468, 4.77, None),
        (20.742, 2.212, 1.84666),
        (45.455, 1.072, None),
        (-138.775, 2.3, 1.7725),  # 5
        (74.049, d6, None),
        (392.213, 1.5, 1.84666),
        (41.627, 2.809, 1.7725),
        (-61.018, 0.378, None),
        (33.924, 2.076, 1.834),  # 10
        (81.323, 0.2, None),
        (16.03, 5.92, 1.804),
        (88.193, 1.723, None),
        (448.73, 1.4, 1.84666),
        (15.006, 2.785, None),  # 15
        (24.956, 1.4, 1.7552),
        (12.276, 2.92, None),
        (19.344, 4.545, 1.8061),
        (-36.73, 0.66, None),
        (-18.714, 2.0, 1.62004),  # 20
        (-32.553, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889416A/example-1")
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
