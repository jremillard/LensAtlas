"""Zoom lens, 13 elements, 71.4 to 147 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d23
    1: (2.629, 25.14, 8.796, 50.857285),
    2: (18.843, 15.498, 2.224, 50.857784),
    3: (30.143, 1.664, 4.758, 50.857525),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (135.746, 6.3, 1.61272),  # 1
        (-76.8, 2.2, 1.6727),
        (500.0, 0.1, None),
        (87.155, 4.0, 1.58913),
        (-583.829, d5, None),  # 5
        (-776.784, 3.8, 1.78472),
        (-39.912, 1.5, 1.6968),
        (59.749, 2.88, None),
        (-50.859, 1.5, 1.6968),
        (165.681, d10, None),  # 10
        (52.618, 1.5, 1.6727),
        (25.73, 5.2, 1.51823),
        (-101.761, d13, None),
        (48.107, 3.8, 1.51633),
        (-509.683, 0.1, None),  # 15
        (29.336, 4.3, 1.51633),
        (46.202, 10.39, None),
        (-267.21, 3.56, 1.7552),
        (27.163, 7.74, None),
        (42.629, 4.84, 1.60717),  # 20
        (-29.086, 4.65, None),
        (-23.705, 1.5, 1.63854),
        (-93.34, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4372654A/embodiment-2")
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
