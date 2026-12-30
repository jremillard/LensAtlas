"""Zoom lens, 17 elements, 36 to 102 mm, f/3.57. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d15, d29
    1: (0.61, 16.389, 9.57, 47.438296),
    2: (10.38, 10.103, 6.086, 57.208834),
    3: (19.153, 5.687, 1.728, 65.986117),
}


def rows(d5, d12, d15, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (126.0, 1.2, 1.86074),  # 1
        (53.8, 8.5, 1.56883),
        (-715.0, 0.2, None),
        (43.5, 6.6, 1.6935),
        (227.997, d5, None),  # 5
        (198.0, 0.9, 1.84042),
        (19.3, 5.0, None),
        (684.623, 4.4, 1.7847),
        (-23.8, 0.9, 1.78797),
        (82.5, 0.9, None),  # 10
        (26.0, 1.8, 1.80518),
        (30.823, d12, None),
        (-21.78, 1.0, 1.6935),
        (32.384, 5.4, 1.79631),
        (-53.85, d15, None),  # 15
        (99.366, 3.8, 1.62041),
        (-74.78, 0.2, None),
        (77.588, 7.1, 1.56384),
        (-27.224, 1.0, 1.79504),
        (-67.643, 0.2, None),  # 20
        (32.846, 5.6, 1.48749),
        (-265.336, 7.1, None),
        (-151.036, 5.5, 1.80454),
        (29.181, 2.6, None),
        (690.119, 2.7, 1.62041),  # 25
        (-50.204, 0.2, None),
        (41.405, 7.1, 1.51118),
        (-22.753, 1.0, 1.78797),
        (-149.953, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4576445A/example-3")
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
