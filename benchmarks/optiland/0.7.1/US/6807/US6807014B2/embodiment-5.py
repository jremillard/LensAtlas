"""Zoom photo system for a microscope, 45 to 360 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d17, d25
    1: (83.563, 24.024, 1.475, 34.393),
    2: (61.402, 9.531, 7.929, 64.593),
    3: (4.112, 75.69, 19.645, 44.008),
}


def rows(d8, d11, d17, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 121.0, None),  # 1
        (65.4479, 4.36, 1.48749),
        (-107.6643, 0.34, None),
        (188.4021, 3.572, 1.497),
        (-51.8179, 2.9997, 1.834),  # 5
        (-1777.6225, 37.8461, None),
        (134.0885, 4.1, 1.48749),
        (-97.8666, d8, None),
        (90.024, 2.0, 1.755),
        (21.3734, 1.5, 1.7847),  # 10
        (37.7178, d11, None),
        (INF, 1.0, None),
        (17.1901, 4.5101, 1.76182),
        (8.9873, 2.856, 1.497),
        (-81.2442, 6.7864, None),  # 15
        (23.5931, 2.1, 1.741),
        (-71.7369, d17, None),
        (INF, 6.0, None),
        (38.6343, 1.2, 1.755),
        (8.5656, 2.3709, None),  # 20
        (-7.1479, 1.8251, 1.7859),
        (47.4848, 3.8636, 1.6516),
        (-12.5359, 0.1, None),
        (58.1544, 2.2154, 1.755),
        (-19.3344, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6807014B2/embodiment-5")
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
