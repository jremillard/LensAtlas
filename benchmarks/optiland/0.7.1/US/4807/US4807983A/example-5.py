"""Camera lens, 8 elements, 50.4 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d16
    1: (INF, 4.2, 0.8, 0.8, 40.362157),
    2: (74.281573, 10.6, 24.1, 26.1, 40.308462),
}


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-325.25, 2.2, 1.72),  # 1
        (-59.14, 0.15, None),
        (21.27, 3.24, 1.7725),
        (77.63, 0.97, None),
        (-133.47, 1.5, 1.60562),  # 5
        (18.75, d6, None),
        (INF, 3.8, None),
        (-16.41, 1.67, 1.7552),
        (-59.43, 3.65, 1.7725),
        (-19.4, 0.15, None),  # 10
        (-258.63, 2.4, 1.7725),
        (-40.59, d12, None),
        (150.63, 1.9, 1.65844),
        (-899.48, d14, None),
        (62.71, 1.75, 1.62299),  # 15
        (43.02, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4807983A/example-5")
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
