"""Camera lens, 6 elements, 146.93 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d13
    1: (INF, 28.93, 79.403591),
    2: (5802.8, 23.72, 84.733591),
    3: (1035.2, 1.2, 107.123591),
}


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (52.387, 10.08, 1.72916),  # 1
        (298.0, 0.24, None),
        (45.946, 5.51, 1.618),
        (70.508, 5.09, None),
        (229.782, 3.0, 1.64769),  # 5
        (31.12, 10.08, None),
        (INF, d7, None),
        (228.837, 5.04, 1.804),
        (-317.405, 2.39, None),
        (-50.887, 2.0, 1.69895),  # 10
        (256.227, 6.22, None),
        (564.33, 6.59, 1.834),
        (-60.462, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6313955B1/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
