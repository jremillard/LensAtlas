"""Zoom lens, 16 elements, 82 to 196 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d14, d19, d29
    1: (11.0637, 0.6383, 2.7881, 26.5587, 17.2143, 54.4445),
    2: (11.0637, 0.6383, 39.4226, 2.8671, 4.2714, 54.4445),
}


def rows(d2, d5, d7, d14, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (120.657, 8.5, 1.49782),  # 1
        (-554.205, d2, None),
        (72.341, 3.5, 1.80458),
        (54.342, 11.5, 1.49782),
        (551.732, d5, None),  # 5
        (710.722, 3.0, 1.54814),
        (168.916, d7, None),
        (-213.443, 2.0, 1.56384),
        (46.868, 5.0, None),
        (-102.959, 2.0, 1.64),  # 10
        (39.173, 5.6, 1.7847),
        (4071.027, 2.5, None),
        (-78.039, 2.5, 1.64),
        (255.373, d14, None),
        (141.217, 5.0, 1.51835),  # 15
        (-86.876, 0.2, None),
        (248.806, 7.0, 1.56384),
        (-44.214, 2.3, 1.75692),
        (-185.331, d19, None),
        (33.918, 7.0, 1.49782),  # 20
        (321.251, 0.2, None),
        (41.811, 5.0, 1.5168),
        (132.311, 1.0, None),
        (373.718, 3.0, 1.80384),
        (37.137, 19.22, None),  # 25
        (72.857, 5.5, 1.64831),
        (-67.772, 5.26, None),
        (-31.71, 3.0, 1.79668),
        (-84.533, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5309284A/embodiment-1")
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
print(json.dumps(out))
