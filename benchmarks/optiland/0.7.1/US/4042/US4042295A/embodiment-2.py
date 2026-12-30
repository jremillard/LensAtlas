"""Endoscope objective, 4 elements, 1.506 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.075  # no value depends on it

POSITIONS = {  # d6, d11
    1: (1.424, 3.331),
    2: (1.2, 3.555),
    3: (0.912, 3.843),
    4: (0.62, 4.135),
}


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 0.3, 1.51633),  # 1
        (1.392, 0.4, None),
        (INF, 2.4, 1.8061),
        (INF, 0.1, None),
        (INF, 2.2, 1.8061),  # 5
        (INF, d6, None),
        (INF, 1.0, 1.6968),
        (-4.09, 0.2, None),
        (3.902, 1.5, 1.62041),
        (-2.19, 0.5, 1.78472),  # 10
        (-6.541, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4042295A/embodiment-2")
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
print(json.dumps(out))
