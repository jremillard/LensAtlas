"""Zoom lens, 15 elements, 0.666 to 2.863 mm, f/1.2 to 1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.033  # no value depends on it

POSITIONS = {  # d6, d11, d13, d30
    1: (0.063, 1.529, 0.501, 0.8709659),
    2: (0.635, 0.929, 0.529, 0.8708475),
    3: (1.635, 0.278, 0.18, 0.8688493),
}


def rows(d6, d11, d13, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (6.626, 0.139, 1.805),  # 1
        (2.734, 0.077, None),
        (2.734, 0.499, 1.62),
        (-21.705, 0.008, None),
        (2.806, 0.233, 1.667),  # 5
        (18.186, d6, None),
        (6.973, 0.077, 1.713),
        (1.143, 0.317, None),
        (-1.817, 0.077, 1.62),
        (1.817, 0.213, 1.805),  # 10
        (INF, d11, None),
        (-1.237, 0.077, 1.744),
        (-4.629, d13, None),
        (6.802, 0.213, 1.62),
        (-2.883, 0.008, None),  # 15
        (4.703, 0.17, 1.62),
        (-7.12, 0.077, None),
        (INF, 0.387, 1.517),
        (INF, 0.116, None),
        (INF, 0.139, None),  # 20
        (2.294, 0.224, 1.62),
        (-7.306, 0.008, None),
        (1.225, 0.221, 1.62),
        (2.66, 0.31, None),
        (-1.29, 0.166, 1.847),  # 25
        (1.29, 0.252, None),
        (-70.722, 0.255, 1.713),
        (-0.947, 0.008, None),
        (1.137, 0.174, 1.62),
        (4.42, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4217033A/table")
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
