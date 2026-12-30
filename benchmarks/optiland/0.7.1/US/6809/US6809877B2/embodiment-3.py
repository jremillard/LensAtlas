"""Zoom projection lens, 1.23 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 83.2  # of the object

POSITIONS = {  # d6, d10, d13, d15
    1: (0.376, 0.775, 0.185, 0.037),
    2: (0.312, 0.34, 0.615, 0.106),
    3: (0.214, 0.336, 0.445, 0.378),
}


def rows(d6, d10, d13, d15):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (3.991, 0.211, 1.7725),  # 1
        (-253.569, 0.007, None),
        (2.16, 0.082, 1.497),
        (0.786, 0.42, None),
        (-1.92, 0.063, 1.8081),  # 5
        (2.14, d6, None),
        (-2.055, 0.181, 1.834),
        (-1.474, 0.007, None),
        (2.193, 0.213, 1.84666),
        (-5.103, d10, None),  # 10
        (7.502, 0.176, 1.58913),
        (-1.22, 0.061, 1.53172),
        (26.69, d13, None),
        (12.626, 0.137, 1.58913),
        (-2.224, d15, None),  # 15
        (1.422, 0.043, 1.84666),
        (0.949, 0.238, None),
        (-0.699, 0.054, 1.84666),
        (2.214, 0.332, 1.62041),
        (-1.055, 0.007, None),  # 20
        (7.52, 0.328, 1.6968),
        (-1.531, 0.007, None),
        (3.554, 0.231, 1.80518),
        (-6.081, 0.487, None),
        (INF, 1.298, 1.5168),  # 25
        (INF, -0.002767424, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809877B2/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
