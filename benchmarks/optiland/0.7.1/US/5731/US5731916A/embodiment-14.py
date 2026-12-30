"""Complete optics of a stiff endoscope with five relays, 1.92 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.096  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.51633),  # 1
    (INF, 0.2, None),
    (INF, 0.2, 1.788),
    (0.602, 0.25, None),
    (INF, 1.2312, 1.788),  # 5
    (INF, 2.6688, 1.788),
    (-1.999, 0.83, None),
    (7.352, 1.8, 1.6228),
    (-1.608, 0.5, 1.84666),
    (-3.771, 1.31, None),  # 10
    (-1.423, 0.51, 1.72825),
    (INF, 2.26, 1.788),
    (-2.742, 8.47, None),
    (9.784, 12.42, 1.6398),
    (4.0, 12.33, 1.56883),  # 15
    (-10.832, 2.0, None),
    (10.832, 12.33, 1.56883),
    (-4.0, 12.42, 1.6398),
    (-9.784, 9.0, None),
    (9.784, 12.42, 1.6398),  # 20
    (4.0, 12.33, 1.56883),
    (-10.832, 2.0, None),
    (10.832, 12.33, 1.56883),
    (-4.0, 12.42, 1.6398),
    (-9.784, 9.0, None),  # 25
    (9.784, 12.42, 1.6398),
    (4.0, 12.33, 1.56883),
    (-10.832, 2.0, None),
    (10.832, 12.33, 1.56883),
    (-4.0, 12.42, 1.6398),  # 30
    (-9.784, 9.0, None),
    (9.784, 12.42, 1.6398),
    (4.0, 12.33, 1.56883),
    (-10.832, 2.0, None),
    (10.832, 12.33, 1.56883),  # 35
    (-4.0, 12.42, 1.6398),
    (-9.784, 9.0, None),
    (9.784, 12.42, 1.6398),
    (4.0, 12.33, 1.56883),
    (-10.832, 2.0, None),  # 40
    (10.832, 12.33, 1.56883),
    (-4.0, 12.42, 1.6398),
    (-9.784, 4.268751, None),  # 43
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5731916A/embodiment-14")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
