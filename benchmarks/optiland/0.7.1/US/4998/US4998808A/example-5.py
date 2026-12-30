"""Zoom lens, 9 elements, 36.046 to 78.012 mm, f/3.6 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (10.5805, 9.296166),
    2: (4.6315, 27.548237),
    3: (1.3255, 49.501691),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (15.855, 3.3, 1.54814),  # 1
        (55.214, 1.8, None),
        (-32.377, 2.0, 1.79668),
        (14.43, 2.0, None),
        (23.497, 4.0, 1.51835),  # 5
        (-49.678, 0.6, None),
        (37.615, 4.6, 1.53172),
        (-9.497, 1.7, 1.80458),
        (-14.401, 2.5319, None),
        (125.33, 1.3, 1.51835),  # 10
        (-125.33, d11, None),
        (-35.552, 2.8, 1.80458),
        (-15.907, 1.8, None),
        (-14.971, 1.0, 1.80458),
        (-38.073, 2.6, None),  # 15
        (-14.368, 1.2, 1.6968),
        (-76.229, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4998808A/example-5")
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
