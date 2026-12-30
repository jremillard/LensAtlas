"""Projection zoom lens for microfilm, 32.4 to 45 mm, F/5, 8 lenses. Optiland 0.7.1.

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

POSITIONS = {  # d9, d10, d15
    1: (6.0, 1.0, 12.6),
    2: (2.36, 6.32, 6.284),
    3: (0.34, 10.01, 1.591),
}


def rows(d9, d10, d15):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (19.127, 2.3, 1.6676),  # 1
        (730.156, 2.5, None),
        (-18.973, 2.65, 1.683),
        (34.338, 3.3, None),
        (97.167, 2.8, 1.5688),  # 5
        (-16.729, 0.4, None),
        (32.699, 1.0, 1.6734),
        (19.129, 3.1, 1.6031),
        (-71.296, d9, None),
        (INF, d10, None),  # 10
        (-25.223, 2.4, 1.805),
        (65.263, 5.3, None),
        (590.702, 1.2, 1.72),
        (35.602, 2.5, 1.666),
        (214.217, d15, None),  # 15
        (INF, 3.0, 1.52),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4909615A/embodiment-2")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_1"] = None  # this program cannot calculate it
out["image_2"] = None  # this program cannot calculate it
out["image_3"] = None  # this program cannot calculate it
print(json.dumps(out))
