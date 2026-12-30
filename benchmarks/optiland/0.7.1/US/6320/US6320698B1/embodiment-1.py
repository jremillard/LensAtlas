"""Zoom lens, 15 elements, 28.8 to 83.22 mm, f/3.52 to 4.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15, d21, d27
    1: (41.76003, 1.51227, 20.48832, 38.761149),
    2: (1.28383, 19.31217, 2.68842, 56.596779),
}


def rows(d9, d15, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (149.991, 3.0, 1.62041),  # 1
        (323.992, 0.1, None),
        (72.859, 1.7, 1.713),
        (25.449, 8.1, None),
        (-579.75, 1.2, 1.77279),  # 5
        (34.197, 3.5, 1.80458),
        (59.886, 0.1, None),
        (33.227, 2.4, 1.86074),
        (43.3009, d9, None),
        (36.639, 1.2, 1.86074),  # 10
        (22.699, 7.4, 1.48749),
        (-29.749, 1.2, 1.58144),
        (-55.364, 0.1, None),
        (33.652, 3.6, 1.62041),
        (-516.6524, d15, None),  # 15
        (INF, 1.5, None),
        (-104.82, 1.9, 1.7847),
        (-32.631, 1.0, 1.5168),
        (4434.0, 1.2, None),
        (-52.62, 1.2, 1.56384),  # 20
        (37.001, d21, None),
        (319.0, 5.5, 1.58913),
        (-29.749, 0.1, None),
        (92.773, 3.7, 1.61025),
        (-76.518, 2.8, None),  # 25
        (-29.81, 1.2, 1.79504),
        (-155.945, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6320698B1/embodiment-1")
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
