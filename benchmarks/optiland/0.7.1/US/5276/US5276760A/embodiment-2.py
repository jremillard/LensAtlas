"""Zoom lens, 14 elements, 2.829 to 45.54 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.14  # no value depends on it
DISTANCE = 0.42162  # of the object

POSITIONS = {  # d13, d16, d21, d32
    1: (3.348, 5.719, 11.077, 19.10221),
    2: (0.53, 12.703, 6.912, 19.08961),
    3: (2.566, 16.438, 1.14, 19.06944),
}


def rows(d13, d16, d21, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (INF, 1.0614, 1.51633),  # 1
        (INF, 2.6111, None),
        (-5.0693, 0.5625, 1.78472),
        (9.3861, 2.1653, 1.53113),
        (-4.165, 0.1698, None),  # 5
        (246.5711, 1.0826, 1.713),
        (-9.5548, 0.1592, None),
        (5.3283, 1.4117, 1.713),
        (8.3384, 0.1061, None),
        (3.8773, 1.3692, 1.713),  # 10
        (10.5833, 0.5944, 1.5927),
        (2.3585, 3.4177, None),
        (INF, d13, None),
        (15.4576, 3.1264, 1.48749),
        (-18.3761, 2.1018, 1.5927),  # 15
        (INF, d16, None),
        (171.6296, 2.1228, 1.834),
        (-6.2371, 1.0614, 1.6968),
        (9.2109, 1.2737, None),
        (-5.0872, 1.2206, 1.6968),  # 20
        (-8.7247, d21, None),
        (50.5648, 1.5585, 1.6968),
        (-16.9216, 0.2123, None),
        (14.8884, 3.5324, 1.6968),
        (-11.1969, 3.738, 1.834),  # 25
        (16.0921, 5.2997, None),
        (INF, 17.5027, 1.54869),
        (INF, 0.1061, None),
        (INF, 1.0614, 1.52287),
        (INF, 0.1061, None),  # 30
        (INF, 1.5921, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5276760A/embodiment-2")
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
out["f_III"] = focal_length(build(table[16:21]))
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
