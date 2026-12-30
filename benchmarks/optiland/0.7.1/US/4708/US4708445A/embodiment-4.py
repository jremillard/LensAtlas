"""Camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d16
    1: (INF, 0.0031, 0.755396),
    2: (2.38326, 0.151, 1.259887),
}


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (1.1102, 0.0396, 1.68893),  # 1
        (0.7068, 0.045, None),
        (3.2268, 0.0634, 1.713),
        (-1.6134, d4, None),
        (0.464, 0.148, 1.7725),  # 5
        (1.023, 0.0274, None),
        (-6.5917, 0.0235, 1.58921),
        (0.43, 0.2134, None),
        (-0.4558, 0.0215, 1.6825),
        (1.7661, 0.1073, 1.72),  # 10
        (-0.6363, 0.002, None),
        (-1.3843, 0.0446, 1.72),
        (-0.6025, 0.002, None),
        (2.1499, 0.0775, 1.72916),
        (-0.5743, 0.0255, 1.7552),  # 15
        (-3.4128, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4708445A/embodiment-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
