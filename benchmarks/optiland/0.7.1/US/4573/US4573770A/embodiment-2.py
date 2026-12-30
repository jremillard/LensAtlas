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
    1: (26.7082, 11.0252, 42.427579),
    2: (29.169, 5.136, 45.857518),
}


def rows(d6, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (136.5419, 2.912, 1.456),  # 1
        (-73.1087, 0.3112, None),
        (29.9494, 3.9034, 1.43389),
        (-111.3338, 1.1629, None),
        (-100.3938, 1.6917, 1.79952),  # 5
        (148.9689, d6, None),
        (-54.0767, 1.471, 1.80518),
        (-18.9307, 0.8277, 1.6134),
        (21.4914, d9, None),
        (100.5557, 0.8159, 1.70154),  # 10
        (15.124, 2.1685, 1.726),
        (-56.5946, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4573770A/embodiment-2")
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
