"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (56.288, 45.837296),
    2: (1.116, 65.714727),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (94.018, 2.5, 1.72),  # 1
        (29.091, 9.8, None),
        (-90.085, 1.8, 1.757),
        (76.554, 2.46, None),
        (59.156, 6.0, 1.8061),  # 5
        (-124.841, d6, None),
        (43.763, 6.0, 1.62041),
        (624.786, 0.1, None),
        (48.749, 4.0, 1.62041),
        (122.376, 3.5, None),  # 10
        (37.221, 7.5, 1.62041),
        (-42.933, 1.55, 1.757),
        (93.708, 2.83, None),
        (-160.76, 1.53, 1.7552),
        (26.176, 4.81, None),  # 15
        (239.203, 4.5, 1.7859),
        (-42.526, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4523813A/embodiment-1")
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
