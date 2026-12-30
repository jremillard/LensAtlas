"""Telephoto lens, 7 elements, 100 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d6, d9, d12
    1: (20.5368, 10.5959, 47.168072),
    2: (22.545, 3.925, 51.851939),
}


def rows(d6, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (175.8447, 2.9072, 1.497),  # 1
        (-77.8818, 0.3116, None),
        (29.0626, 4.3123, 1.43389),
        (-81.538, 1.1616, None),
        (-76.2256, 1.6898, 1.8044),  # 5
        (212.5711, d6, None),
        (-118.6128, 1.4691, 1.80518),
        (-24.981, 0.8274, 1.6134),
        (23.6617, d9, None),
        (193.4989, 0.815, 1.68893),  # 10
        (19.8467, 2.1665, 1.70154),
        (-70.201, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4573770A/embodiment-3")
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
