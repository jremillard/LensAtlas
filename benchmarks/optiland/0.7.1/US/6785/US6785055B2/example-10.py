"""Zoom lens, 14 elements, 26.5 to 30.7 mm, f/2.48 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d18, d24, d32
    1: (4.0, 3.0, 12.0, 16.4, 6.2, 0.544),
    2: (3.729, 8.425, 6.846, 19.143, 3.457, 0.544),
    3: (3.688, 13.622, 1.69, 22.0, 0.6, 0.544),
}


def rows(d8, d11, d13, d18, d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (68.058, 2.4, 1.713),  # 1
        (33.084, 7.5, None),
        (169.68, 5.4, 1.744),
        (-83.378, 0.2, None),
        (95.571, 1.8, 1.713),  # 5
        (28.321, 11.8, None),
        (-26.153, 1.7, 1.713),
        (-48.98, d8, None),
        (-46.41, 1.8, 1.71736),
        (145.725, 8.5, 1.7725),  # 10
        (-35.976, d11, None),
        (52.776, 5.0, 1.805),
        (-3005.892, d13, None),
        (93.398, 1.4, 1.62041),
        (21.695, 2.1, None),  # 15
        (25.925, 2.8, 1.80518),
        (41.165, 4.8, None),
        (INF, d18, None),
        (302.837, 8.2, 1.4931),
        (-27.451, 1.2, None),  # 20
        (-29.332, 1.9, 1.74),
        (102.243, 4.6, None),
        (-208.87, 6.9, 1.4931),
        (-42.466, d24, None),
        (328.754, 7.6, 1.4931),  # 25
        (-56.545, 0.2, None),
        (68.314, 7.9, 1.4931),
        (-160.366, 27.6, None),
        (INF, 26.0, 1.5168),
        (INF, 5.0, None),  # 30
        (INF, 3.0, 1.50847),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785055B2/example-10")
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
