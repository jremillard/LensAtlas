"""Zoom lens, 9 elements, 3.663 to 13.938 mm, f/2.36 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d10, d17, d21
    1: (6.62, 23.636, 1.779, 3.651672),
    2: (2.877, 7.445, 21.713, 3.699098),
}


def rows(d2, d10, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (100.0, 2.2, 1.492),  # 1
        (124.0, d2, None),
        (61.444, 2.5, 1.847),
        (-61.444, 0.15, None),
        (94.052, 0.7, 1.773),  # 5
        (10.713, 2.2, None),
        (-35.234, 0.7, 1.755),
        (11.98, 0.45, None),
        (18.255, 1.77, 1.847),
        (75.7, d10, None),  # 10
        (INF, 0.9, None),
        (6.946, 3.23, 1.804),
        (-46.406, 0.459, None),
        (-11.751, 2.16, 1.755),
        (6.417, 0.451, None),  # 15
        (14.679, 2.24, 1.835),
        (-14.679, d17, None),
        (13.783, 1.83, 1.517),
        (-27.447, 0.599652, None),
        (INF, 3.7, 1.517),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5644433A/example-2")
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
