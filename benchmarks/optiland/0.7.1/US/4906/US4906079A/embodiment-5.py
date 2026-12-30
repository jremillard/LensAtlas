"""Zoom lens, 9 elements, 9.291 to 26.234 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.501, 16.712, 0.2455874),
    2: (9.247, 1.21, 7.356, 0.2457057),
    3: (16.481, 0.5, 0.832, 0.2455539),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (23.8234, 1.2, 1.84666),  # 1
        (18.6794, 0.57, None),
        (20.0086, 6.3, 1.6968),
        (177.862, d4, None),
        (33.4039, 0.9, 1.6968),  # 5
        (8.6186, 3.5, None),
        (-18.3635, 1.0, 1.6968),
        (38.2427, d8, None),
        (22.4777, 2.0, 1.84666),
        (-128.121, d10, None),  # 10
        (INF, 1.5, None),
        (21.4125, 7.0026, 1.834),
        (-19.9397, 0.4, None),
        (-11.5463, 1.0, 1.84666),
        (24.2984, 1.9619, None),  # 15
        (197.3237, 4.0, 1.6968),
        (-13.1165, 0.15, None),
        (34.9126, 2.9, 1.6968),
        (-34.9024, 1.0, None),
        (INF, 12.0, 1.51633),  # 20
        (INF, 0.3, None),
        (INF, 6.0, 1.54771),
        (INF, 2.5, None),
        (INF, 1.0, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
