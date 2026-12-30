"""Zoom lens, 14 elements, 1 to 5.52 mm, f/1.25 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d28
    1: (0.1332, 2.2157, 2.6044, 0.4587, 0.572947),
    2: (1.3404, 1.0085, 1.7049, 1.3582, 0.572957),
    3: (2.1372, 0.2117, 0.3175, 2.7457, 0.576702),
}


def rows(d5, d10, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (9.4632, 0.2173, 1.80518),  # 1
        (3.9788, 0.6941, 1.60311),
        (-11.083, 0.0181, None),
        (3.0476, 0.3863, 1.6968),
        (4.4949, d5, None),  # 5
        (-101.0634, 0.1207, 1.7725),
        (1.9551, 0.3564, None),
        (-2.8723, 0.1207, 1.697),
        (2.1208, 0.3803, 1.84666),
        (-25.1832, d10, None),  # 10
        (INF, d11, None),
        (23.1783, 0.4467, 1.7725),
        (-4.0743, 0.0181, None),
        (3.6035, 0.6157, 1.697),
        (-3.6749, 0.1207, 1.84666),  # 15
        (9.6393, d16, None),
        (-2.0868, 0.1207, 1.6968),
        (-7.081, 0.6045, None),
        (3.6021, 0.6036, 1.8061),
        (-8.6183, 0.0181, None),  # 20
        (3.6281, 0.1207, 1.84666),
        (1.7616, 0.3234, None),
        (6.6746, 0.3863, 1.56384),
        (-3.7392, 0.0181, None),
        (2.4395, 0.4225, 1.60311),  # 25
        (-132.8169, 0.3622, None),
        (INF, 0.664, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-5")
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
