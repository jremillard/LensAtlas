"""Close-up attachment on a 100 mm telephoto lens, 1.057 to 2.088 times life size. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d17, d23
    1: (109.1, 2.5, 45.51),
    2: (63.7, 48.578, 45.51),
}


def rows(d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (74.39, 4.38, 1.6425),  # 1
        (-369.102, 0.2, None),
        (36.993, 7.43, 1.6968),
        (-835.347, 0.98, None),
        (-290.874, 2.0, 1.5927),  # 5
        (27.082, 20.0, None),
        (64.764, 4.3, 1.7859),
        (473.491, 4.77, None),
        (31.18, 4.8, 1.8061),
        (75.635, 1.8, None),  # 10
        (152.788, 1.5, 1.80518),
        (25.817, 11.67, None),
        (-24.386, 1.8, 1.74),
        (-83.74, 4.5, 1.8061),
        (-32.411, 0.15, None),  # 15
        (250.715, 4.6, 1.72),
        (-54.589, d17, None),
        (-906.318, 3.7, 1.80518),
        (-67.189, 5.36, None),
        (-51.897, 1.5, 1.8061),  # 20
        (47.12, 10.2, None),
        (50.044, 5.43, 1.51633),
        (-466.238, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5216546A/example-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
out["fa"] = focal_length(build(table[0:6]))
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
