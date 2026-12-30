"""Light field camera optics of a microscope, third example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (76.9808, 7.0, 1.68893),  # 1
    (27.6536, 1.5072, None),
    (29.0431, 11.0, 1.497),
    (-32.9997, 2.5, 1.68893),
    (-92.8698, 16.4761, None),  # 5
    (INF, 4.3704, 1.80518),
    (-59.6493, 116.2472, None),
    (22.6263, 12.0, 1.68893),
    (18.101, 11.5285, None),
    (-20.8339, 11.3423, 1.80518),  # 10
    (33.6167, 4.2808, 1.43875),
    (-33.6167, 0.2, None),
    (52.2573, 12.0, 1.43875),
    (1830.5649, 6.1144, None),
    (-189.8306, 3.4331, 1.80518),  # 15
    (-38.9492, 20.0379, None),
    (INF, 6.25, 1.56384),
    (INF, 11.0, None),
    (35.0232, 5.5, 1.497),
    (-64.8748, 4.5, None),  # 20
    (-50.5176, 2.0, 1.801),
    (INF, 41.989, None),
    (62.6438, 3.0, 1.80518),
    (-77.4269, 8.3202, None),
    (-26.963, 2.0, 1.801),  # 25
    (40.795, 38.5908, None),
    (88.3639, 2.8, 1.80518),
    (57.3177, 4.3, None),
    (121.5478, 5.0, 1.497),
    (-35.0232, 23.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US11150454B2/example-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
out["f_camera"] = focal_length(build(ROWS[18:30]))
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
