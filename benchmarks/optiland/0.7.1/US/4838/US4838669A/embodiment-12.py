"""Zoom lens, 7 elements, 35 to 70 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (12.26, 7.00023),
    2: (6.129, 22.121667),
    3: (2.042, 42.280982),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.37, 2.62, 1.744),  # 1
        (39.177, 1.46, None),
        (-19.525, 1.57, 1.8044),
        (20.977, 0.84, None),
        (26.81, 6.85, 1.56873),  # 5
        (-18.461, 0.15, None),
        (38.341, 2.75, 1.56873),
        (-34.565, 1.48, None),
        (INF, d9, None),
        (401.98, 2.88, 1.53172),  # 10
        (-20.853, 0.19, None),
        (-43.155, 1.2, 1.741),
        (67.947, 5.39, None),
        (-12.006, 1.75, 1.72916),
        (-32.003, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-12")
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
