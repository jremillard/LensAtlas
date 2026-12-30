"""Zoom lens, 17 elements, 81.6 to 392 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d26, d29
    1: (4.81, 70.2, 3.99, 36.42, 8.55, 55.56),
    2: (34.24, 31.01, 13.75, 20.56, 9.74, 70.22),
    3: (49.46, 2.0, 27.54, 15.83, 2.0, 82.69),
}


def rows(d5, d13, d18, d21, d26, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (179.636, 2.5, 1.834),  # 1
        (74.9086, 10.0, 1.49782),
        (-1035.68, 0.2, None),
        (79.3505, 9.0, 1.49782),
        (-556.1685, d5, None),  # 5
        (133.4658, 4.8, 1.78472),
        (-77.0017, 1.8, 1.8044),
        (123.6346, 4.0, None),
        (-175.3368, 1.7, 1.64),
        (37.3811, 3.5, 1.72825),  # 10
        (60.8225, 5.2, None),
        (-91.0525, 2.0, 1.795),
        (433.3106, d13, None),
        (73.1265, 5.5, 1.5168),
        (-83.8137, 0.2, None),  # 15
        (61.0089, 6.0, 1.5168),
        (-145.1031, 2.0, 1.80518),
        (209.2002, d18, None),
        (-72.8028, 2.0, 1.48749),
        (-154.907, 2.0, None),  # 20
        (INF, d21, None),
        (121.3551, 4.0, 1.48749),
        (-103.9676, 0.1, None),
        (48.3824, 6.0, 1.48749),
        (-47.3576, 1.2, 1.834),  # 25
        (-522.9009, d26, None),
        (1784.6923, 3.7, 1.80518),
        (-30.0632, 1.1, 1.795),
        (39.3186, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8339712B2/example-1")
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
