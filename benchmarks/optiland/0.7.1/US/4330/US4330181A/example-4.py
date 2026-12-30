"""Zoom lens, 13 elements, 51.92 to 194.16 mm, f/4.1 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d24
    1: (4.26, 35.03, 38.011051),
    2: (19.92, 25.25, 46.418868),
    3: (35.67, 12.05, 65.351827),
    4: (46.26, 3.2, 84.49855),
}


def rows(d6, d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (1424.543, 2.0, 1.834),  # 1
        (91.344, 3.23, None),
        (108.199, 6.6, 1.48749),
        (-130.636, 0.1, None),
        (114.625, 4.9, 1.48749),  # 5
        (-198.474, d6, None),
        (-191.827, 1.4, 1.7725),
        (106.316, 4.36, None),
        (-49.308, 1.4, 1.788),
        (35.107, 5.75, 1.84666),  # 10
        (-16518.16, d11, None),
        (94.828, 1.4, 1.6398),
        (28.555, 10.46, 1.497),
        (-85.07, 0.1, None),
        (28.669, 7.54, 1.618),  # 15
        (91.643, 0.2, None),
        (55.099, 2.86, 1.64),
        (74.395, 3.48, None),
        (-297.878, 1.8, 1.84666),
        (509.166, 23.62, None),  # 20
        (45.494, 4.34, 1.834),
        (-138.486, 2.38, None),
        (-27.219, 1.5, 1.883),
        (334.498, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4330181A/example-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
