"""Camera lens, 11 elements, 300 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d19
    1: (INF, 78.913, 23.602, 110.036812),
    2: (3224.39682, 95.713, 6.802, 110.166774),
}


def rows(d8, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (396.963, 15.0, 1.62041),  # 1
        (-856.209, 0.4, None),
        (169.663, 25.0, 1.49782),
        (-848.7, 2.35, None),
        (-708.0, 5.0, 1.75692),  # 5
        (295.194, 1.4, None),
        (171.269, 16.0, 1.49782),
        (686.191, d8, None),
        (1756.745, 10.0, 1.79504),
        (-140.24, 3.0, 1.51454),  # 10
        (138.77, 9.626, None),
        (-165.595, 3.95, 1.58913),
        (87.786, d13, None),
        (628.332, 1.5, 1.68893),
        (130.0, 7.0, 1.6935),  # 15
        (-727.144, 2.0, None),
        (254.899, 2.35, 1.69895),
        (127.0, 8.5, 1.6968),
        (-169.604, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4732459A/embodiment-2")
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
out["m_2"] = magnification(lens)
print(json.dumps(out))
