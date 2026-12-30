"""Wide zoom lens, f = 6.7 to 37.7514 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.33  # no value depends on it

POSITIONS = {  # d10, d20, d27, d34
    1: (10.1386, 0.3384, 27.6279, 3.5787),
    2: (2.7928, 25.1843, 2.782, 10.9246),
    3: (1.9015, 27.5755, 0.3908, 11.8158),
}


def rows(d10, d20, d27, d34):
    """Surfaces 1 to 49: radius, thickness, index."""
    return [
        (171.03397, 1.6, 1.804),  # 1
        (47.96261, 7.7, None),
        (-1164.06474, 5.2, 1.80518),
        (-85.80413, 0.1, None),
        (-213.84137, 1.4, 1.64),  # 5
        (67.00359, 6.7, None),
        (-70.18565, 1.3, 1.7725),
        (1134.03565, 0.1, None),
        (197.49492, 2.4, 1.80518),
        (363.36835, d10, None),  # 10
        (342.687, 4.2, 1.64),
        (-75.31097, 0.1, None),
        (739.56743, 4.4, 1.62041),
        (-72.15539, 1.2, 1.80518),
        (-251.79858, 0.1, None),  # 15
        (119.56022, 1.2, 1.80518),
        (50.01014, 6.2, 1.62041),
        (-111.43727, 0.1316, None),
        (39.42205, 5.0, 1.64),
        (709.95305, d20, None),  # 20
        (24.73822, 1.0, 1.7725),
        (13.07289, 2.9, None),
        (124.95274, 0.9, 1.7725),
        (31.74411, 2.9, None),
        (-14.67735, 0.9, 1.7725),  # 25
        (-131.48784, 2.6, 1.92286),
        (-29.25522, d27, None),
        (-60.48733, 2.7, 1.48749),
        (-30.7648, 0.1, None),
        (76.97306, 3.8, 1.64),  # 30
        (-32.17013, 0.75, 1.80518),
        (-47.76822, 0.1, None),
        (20.16241, 3.1, 1.48749),
        (346.12909, d34, None),
        (-34.86889, 0.81, 1.62041),  # 35
        (13.88332, 3.0, 1.80518),
        (21.46045, 6.7, None),
        (49.58193, 5.0, 1.6968),
        (-19.79218, 0.5, None),
        (-19.73736, 3.6, 1.80518),  # 40
        (24.82672, 1.2, None),
        (-246.14528, 2.43, 1.60311),
        (-19.1112, 0.1, None),
        (22.0476, 3.24, 1.6583),
        (-50.15705, 2.0, None),  # 45
        (INF, 9.8, 1.695),
        (INF, 3.0, None),
        (INF, 3.0, 1.51633),
        (INF, 4.2591, None),  # 49
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4730908A/table-2")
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
