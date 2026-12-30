"""Zoom lens, 7 elements, 7.2 to 13.7 mm, f/3.67 to 5.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d11, d15
    1: (17.6827, 1.10865, 3.568565),
    2: (12.09583, 4.82669, 3.568642),
    3: (8.21591, 9.73982, 3.56876),
}


def rows(d3, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (237.2521, 2.5, 1.84666),  # 1
        (-28.9347, 1.1, 1.713),
        (11.4722, d3, None),
        (INF, 1.8, None),
        (37.5717, 1.7, 1.741),  # 5
        (-15.3275, 0.2, None),
        (5.5549, 3.0, 1.64),
        (-9.4581, 1.6, 1.801),
        (4.2146, 1.0, None),
        (-6.6605, 1.8, 1.48749),  # 10
        (-6.1884, d11, None),
        (19.784, 2.5, 1.64),
        (-19.784, 0.5, None),
        (INF, 3.34, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6349002B1/embodiment-2")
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
