"""Zoom lens, 12 elements, -389.004 to 9.032 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.14  # no value depends on it
DISTANCE = 0.66554  # of the object

POSITIONS = {  # d14, d17, d20, d31
    1: (2.388, 9.024, 12.444, 19.52101),
    2: (0.53, 14.326, 9.001, 19.5212),
    3: (2.991, 17.921, 2.945, 19.52733),
}


def rows(d14, d17, d20, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (INF, 0.4337, 1.51633),  # 1
        (INF, 0.3253, None),
        (INF, 0.6506, 1.54869),
        (INF, 0.3253, None),
        (-65.8156, 1.0843, 1.51823),  # 5
        (-3.5782, 0.3361, None),
        (6.1827, 1.1927, 1.6223),
        (-6.1827, 0.5964, None),
        (-7.8297, 0.965, 1.74),
        (2.612, 1.9734, 1.53256),  # 10
        (-10.4147, 2.5698, None),
        (-20.3988, 1.6048, 1.53256),
        (-6.0742, 0.5313, None),
        (INF, d14, None),
        (15.9464, 3.2504, 1.51633),  # 15
        (-15.4875, 2.085, 1.5927),
        (INF, d17, None),
        (-10.5871, 2.1686, 1.834),
        (-4.4433, 1.0843, 1.6968),
        (12.5152, d20, None),  # 20
        (37.2411, 2.1686, 1.6968),
        (-20.5354, 0.2169, None),
        (12.7862, 3.6463, 1.6968),
        (-12.8368, 3.9289, 1.834),
        (13.1533, 4.013, None),  # 25
        (INF, 17.88, 1.54869),
        (INF, 0.1084, None),
        (INF, 1.0843, 1.52287),
        (INF, 0.1084, None),
        (INF, 1.6264, 1.51633),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5276760A/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_III"] = focal_length(build(table[17:20]))
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
