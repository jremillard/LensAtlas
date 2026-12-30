"""Zoom lens, 11 elements, 7.7 to 21.83 mm, f/2 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d8, d14, d16, d21, d23
    1: (9.35, 31.5, 0.99, 3.4, 0.21, 9.023549),
    2: (6.22, 14.51, 14.35, 0.96, 9.42, 9.014867),
    3: (3.85, 1.69, 14.02, 1.79, 24.11, 9.032259),
}


def rows(d5, d8, d14, d16, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-116.579, 1.38, 1.84666),  # 1
        (-28.027, 0.2, None),
        (-60.228, 0.6, 1.883),
        (12.644, 21.98, None),
        (INF, d5, None),  # 5
        (-12.486, 1.8, 1.834),
        (-10.437, 0.7, 1.48749),
        (-18.016, d8, None),
        (-15.679, 1.2, 1.60311),
        (-20.665, 0.2, None),  # 10
        (-136.241, 3.87, 1.497),
        (-28.238, 0.19, None),
        (33.85, 4.9, 1.497),
        (-132.071, d14, None),
        (26.649, 5.53, 1.497),  # 15
        (-137.451, d16, None),
        (-1782.021, 1.0, 1.834),
        (12.527, 6.98, 1.60311),
        (-52.765, 1.09, None),
        (-22.961, 1.0, 1.8061),  # 20
        (-32.848, d21, None),
        (INF, 25.4, 1.58913),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414791B1/embodiment-4")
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
