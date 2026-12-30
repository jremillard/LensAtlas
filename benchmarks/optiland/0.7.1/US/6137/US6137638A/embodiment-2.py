"""Zoom projection lens, 12 elements, 34.082 to 42.602 mm, f/2.02 to 2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d14
    1: (10.994, 9.553, 9.246, 8.357),
    2: (7.139, 11.756, 13.503, 5.752),
    3: (3.93, 12.137, 18.241, 3.843),
}


def rows(d5, d8, d11, d14):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (69.977, 2.3, 1.717),  # 1
        (27.143, 7.2, None),
        (-356.519, 2.5, 1.68893),
        (26.022, 6.5, 1.84666),
        (53.913, d5, None),  # 5
        (69.191, 11.5, 1.8061),
        (-25.615, 2.1, 1.84666),
        (-114.678, d8, None),
        (51.028, 5.7, 1.6968),
        (-101.641, 5.1, None),  # 10
        (INF, d11, None),
        (-36.011, 2.1, 1.51742),
        (26.34, 3.4, 1.84666),
        (38.609, d14, None),
        (-151.707, 2.3, 1.84666),  # 15
        (35.123, 11.1, 1.58913),
        (-43.939, 0.2, None),
        (108.685, 5.7, 1.62041),
        (-110.134, 0.2, None),
        (48.158, 6.4, 1.6228),  # 20
        (347.812, 5.0, None),
        (INF, 30.0, 1.5168),
        (INF, 6.534, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6137638A/embodiment-2")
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
