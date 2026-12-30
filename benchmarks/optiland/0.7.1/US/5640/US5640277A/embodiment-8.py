"""Camera lens, 9 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16
    1: (INF, 17.7982, 1.1978),
    2: (833.22, 6.9395, 12.0566),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (61.3733, 9.0, 1.59319),  # 1
        (435.9947, 0.1, None),
        (43.2731, 10.0, 1.77279),
        (75.2024, 4.8, None),
        (97.1944, 2.4, 1.71736),  # 5
        (29.6561, d6, None),
        (35.4886, 4.6, 1.80454),
        (110.6255, 1.8, None),
        (-234.4505, 2.0, 1.6727),
        (33.7538, 4.5, None),  # 10
        (INF, 4.5, None),
        (-32.2801, 1.8, 1.6727),
        (-154.5386, 7.2, 1.84042),
        (-39.0342, 0.1, None),
        (71.6652, 3.8, 1.77279),  # 15
        (-191.3473, d16, None),
        (-450.6878, 2.0, 1.6968),
        (-301.51, 38.1177, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5640277A/embodiment-8")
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
print(json.dumps(out))
