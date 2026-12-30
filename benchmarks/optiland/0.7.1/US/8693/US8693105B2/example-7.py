"""Zoom projection lens, 18 elements, 10 to 16.4 mm, f/2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.5  # no value depends on it

POSITIONS = {  # d11, d15, d21, d39
    1: (27.9979, 5.0631, 1.0333, 0.001591),
    2: (20.213, 1.0422, 12.8391, 0.003617),
    3: (8.1069, 0.6278, 25.3596, 0.003474),
}


def rows(d11, d15, d21, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (41.6206, 3.7713, 1.5168),  # 1
        (INF, 0.1295, None),
        (29.7794, 1.0359, 1.713),
        (15.5304, 5.1631, None),
        (-68.8546, 0.9323, 1.618),  # 5
        (17.6567, 3.9429, None),
        (-46.8452, 0.7251, 1.7859),
        (58.8265, 1.2903, None),
        (44.9401, 0.8287, 1.76182),
        (20.3125, 5.8002, 1.8061),  # 10
        (-31.0284, d11, None),
        (-15.1858, 0.8028, 1.63854),
        (-132.6224, 0.7126, None),
        (-44.0024, 4.1372, 1.58144),
        (-16.4796, d15, None),  # 15
        (-111.9759, 3.1759, 1.497),
        (-20.6819, 0.5754, None),
        (-22.9086, 0.8028, 1.76182),
        (-49.1414, 0.1523, None),
        (49.3308, 2.47, 1.618),  # 20
        (-67.9405, d21, None),
        (-44.2904, 0.5179, 1.48749),
        (22.8154, 1.2, None),
        (INF, 5.8245, None),
        (41.8849, 1.7003, 1.69895),  # 25
        (-56.5567, 16.3976, None),
        (31.4631, 0.5956, 1.7725),
        (18.0432, 0.6869, None),
        (29.6834, 3.5956, 1.497),
        (-22.1345, 1.1426, None),  # 30
        (-18.6327, 0.6215, 1.7495),
        (30.7321, 0.192, None),
        (37.8583, 2.3906, 1.497),
        (-37.8583, 0.3012, None),
        (29.2036, 3.8136, 1.497),  # 35
        (-21.5389, 5.5426, None),
        (INF, 30.1692, 1.51633),
        (INF, 0.7769, 1.50847),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8693105B2/example-7")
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
