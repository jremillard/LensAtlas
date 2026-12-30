"""Camera lens, 8 elements, 85.02 to 90 mm, f/2.85. Optiland 0.7.1.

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

POSITIONS = {  # d14, d16
    1: (2.63421, 55.736339),
    2: (7.07075, 39.935082),
    3: (1.1523, 62.243434),
}


def rows(d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (55.6538, 5.0, 1.716999),  # 1
        (-2603.3146, 0.1, None),
        (25.1841, 3.4, 1.6935),
        (38.3374, 1.6, None),
        (92.2896, 1.7, 1.61293),  # 5
        (22.1322, 5.51671, None),
        (INF, 4.006, None),
        (-29.3026, 1.7, 1.6727),
        (196.5217, 12.5, 1.713),
        (-39.9515, 0.1, None),  # 10
        (334.0512, 3.5, 1.6968),
        (-73.685, 1.96096, None),
        (2514.2791, 7.0, 1.64831),
        (-49.2645, d14, None),
        (-45.2184, 2.0, 1.79631),  # 15
        (1264.399, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5841590A/embodiment-2")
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
