"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (379.128, 17.122, 1.66557),  # 1
    (1977.151, 0.815, None),
    (203.113, 17.937, 1.713),
    (60.089, 13.657, None),
    (128.617, 5.3, 1.6968),  # 5
    (64.003, 15.083, None),
    (247.45, 26.906, 1.65844),
    (-2561.328, 0.408, None),
    (157.479, 4.484, 1.6968),
    (93.762, 8.969, None),  # 10
    (125.461, 31.39, 1.7495),
    (-933.541, 8.153, None),
    (-1844.376, 20.791, 1.56384),
    (-93.15, 19.16, None),
    (-114.145, 9.784, 1.74443),  # 15
    (-102.73, 3.261, 1.80518),
    (226.659, 5.137, None),
    (-696.014, 13.86, 1.7481),
    (-92.233, 8.153, None),
    (619.643, 15.083, 1.6968),  # 20
    (-186.5, 153.84, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4311367A/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
