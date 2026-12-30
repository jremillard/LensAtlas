"""Zoom lens, 13 elements, 50 to 135 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d11, d13, d24
    1: (INF, 1.708, 32.697, 9.198, 40.073),
    2: (INF, 37.706, 3.338, 2.559, 40.073),
    3: (421.243, 6.488, 35.699, 10.997, 40.073),
}


def rows(d5, d11, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (119.7, 1.75, 1.80518),  # 1
        (55.25, 8.0, 1.6779),
        (290.506, 0.1, None),
        (71.202, 5.2, 1.66672),
        (480.487, d5, None),  # 5
        (-679.158, 1.3, 1.6968),
        (22.576, 4.55, None),
        (-260.766, 1.2, 1.6583),
        (72.886, 0.5, None),
        (32.797, 3.2, 1.80518),  # 10
        (102.552, d11, None),
        (-49.062, 1.2, 1.67025),
        (-140.757, d13, None),
        (520.3, 3.2, 1.6223),
        (-47.86, 0.1, None),  # 15
        (37.413, 6.0, 1.51454),
        (765.579, 0.1, None),
        (24.293, 5.5, 1.51823),
        (-248.661, 2.0, 1.79504),
        (28.696, 35.0, None),  # 20
        (-17.69, 2.0, 1.67003),
        (-24.516, 0.1, None),
        (248.76, 4.5, 1.6228),
        (-58.913, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4448495A/embodiment-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
