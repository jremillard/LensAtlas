"""Copying lens, 8 elements, 99.765 to 100.09 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d12
    1: (1.071, 2.428, 67.72765),
    2: (1.143, 2.356, 71.17224),
    3: (1.357, 2.142, 78.18136),
    4: (2.071, 1.428, 119.3665),
    5: (2.571, 0.928, 170.2922),
}


def rows(d3, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (25.704, 11.424, 1.62285),  # 1
        (-1213.8, 3.57, 1.52928),
        (18.307, d3, None),
        (26.775, 1.142, 1.51871),
        (12.709, 4.284, 1.50178),  # 5
        (45.196, 6.0, None),
        (-50.123, 5.14, 1.50178),
        (-11.567, 2.142, 1.51871),
        (-27.018, d9, None),
        (-18.493, 4.57, 1.52928),  # 10
        (249.9, 12.281, 1.62541),
        (-28.787, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4319810A/embodiment-1")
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
out["f_design"] = focal_length(lens)
print(json.dumps(out))
