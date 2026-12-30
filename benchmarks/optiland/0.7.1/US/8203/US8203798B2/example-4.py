"""Endoscope objective with focusing, 9 elements, 1.46 mm, f/7.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 14
EPD = 0.068  # no value depends on it

POSITIONS = {  # d11, d14
    1: (0.2, 1.52),
    2: (0.24, 1.48),
}


def rows(d11, d14):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.45, 1.88814),  # 1
        (2.0, 0.86, None),
        (2.799, 0.27, 1.77621),
        (0.995, 0.28, None),
        (INF, 0.3, 1.52498),  # 5
        (INF, 0.02, None),
        (5.869, 0.34, 1.73234),
        (-5.869, 0.21, 1.85504),
        (-7.222, 0.14, None),
        (3.341, 1.22, 1.85504),  # 10
        (1.425, d11, None),
        (3.024, 0.7, 1.77621),
        (-1.505, 0.2, None),
        (INF, d14, None),
        (32.03, 0.2, 1.77621),  # 15
        (2.664, 0.29, None),
        (2.161, 0.96, 1.73234),
        (-2.794, 0.28, 1.85504),
        (9.518, 0.2, None),
        (INF, 0.4, 1.51564),  # 20
        (INF, 0.28, None),
        (INF, 0.8, 1.51825),
        (INF, 0.55, 1.61379),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8203798B2/example-4")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
