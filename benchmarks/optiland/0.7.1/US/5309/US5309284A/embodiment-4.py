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
    1: (11.5679, 1.584, 3.8628, 24.6582, 18.3837, 57.463),
    2: (11.5679, 1.584, 40.5209, 1.9164, 4.4674, 57.463),
}


def rows(d2, d5, d7, d14, d19, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (116.691, 9.0, 1.49782),  # 1
        (-661.977, d2, None),
        (70.631, 3.3, 1.80458),
        (53.071, 11.7, 1.49782),
        (479.717, d5, None),  # 5
        (698.465, 3.4, 1.54814),
        (156.736, d7, None),
        (-217.11, 2.0, 1.62041),
        (44.656, 4.3, None),
        (-168.354, 2.0, 1.6516),  # 10
        (36.75, 5.6, 1.80458),
        (803.759, 2.4, None),
        (-64.233, 2.7, 1.6935),
        (1198.177, d14, None),
        (INF, 3.8, 1.51835),  # 15
        (-95.162, 0.2, None),
        (124.565, 7.8, 1.51835),
        (-43.834, 2.3, 1.80458),
        (-91.709, d19, None),
        (35.812, 7.0, 1.49782),  # 20
        (100.998, 0.2, None),
        (43.073, 5.0, 1.53996),
        (70.176, 1.5, None),
        (61.484, 3.0, 1.80458),
        (33.838, 17.3, None),  # 25
        (72.257, 5.7, 1.62588),
        (-60.146, 3.84, None),
        (-33.527, 3.0, 1.744),
        (-118.845, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5309284A/embodiment-4")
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
