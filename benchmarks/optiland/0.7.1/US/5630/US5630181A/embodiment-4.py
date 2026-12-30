"""Zoom lens, 11 elements, 38.999 to 153.9623 mm, f/4.55 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15, d21
    1: (2.1456, 4.3535, 2.5883, 17.114, 7.9514),
    2: (13.2084, 2.5478, 4.3939, 9.5066, 27.8832),
    3: (25.8788, 1.8932, 5.0485, 2.0194, 64.4781),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (53.7895, 4.291, 1.48749),  # 1
        (-43.149, 1.388, 1.84666),
        (-72.4661, d3, None),
        (-32.7666, 1.01, 1.835),
        (22.712, 1.01, None),  # 5
        (19.4978, 2.777, 1.80518),
        (-53.2461, 0.505, None),
        (-21.8572, 1.01, 1.835),
        (-953.9896, d9, None),
        (1262.136, 2.019, 1.48749),  # 10
        (-19.4641, d11, None),
        (INF, 2.272, None),
        (25.8759, 4.418, 1.48749),
        (-11.8657, 1.262, 1.84666),
        (-21.49, d15, None),  # 15
        (-68.3213, 3.408, 1.84666),
        (-20.2172, 1.136, None),
        (-24.2361, 1.262, 1.835),
        (-173.3014, 4.544, None),
        (-13.8093, 1.515, 1.757),  # 20
        (-57.0356, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5630181A/embodiment-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
