"""Zoom lens, 7 elements, 7.5 to 21 mm, f/2.8 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.39  # no value depends on it

POSITIONS = {  # d6, d7, d15
    1: (36.617, 8.89, 9.222119),
    2: (15.448, 6.22, 11.89162),
    3: (3.0, 1.0, 17.11201),
}


def rows(d6, d7, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (23.515, 2.0, 1.6968),  # 1
        (12.7143, 5.0, None),
        (115.2348, 1.2, 1.6968),
        (16.9099, 1.2716, None),
        (14.5437, 3.0, 1.6727),  # 5
        (29.3162, d6, None),
        (INF, d7, None),
        (9.4048, 9.1895, 1.6968),
        (-63.0975, 1.0, None),
        (-9.3636, 1.4285, 1.6727),  # 10
        (9.5615, 0.7, None),
        (25.143, 3.0, 1.6968),
        (-22.5982, 0.1624, None),
        (16.5896, 5.7135, 1.6968),
        (-107.093, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4973143A/embodiment-3")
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
