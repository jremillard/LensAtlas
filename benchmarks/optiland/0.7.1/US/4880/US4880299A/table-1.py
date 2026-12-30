"""Laser scanning lens, 9 elements, 50 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 21.461, None),  # 1
    (-108.861, 3.0, 1.51508),
    (-68.207, 2.5, None),
    (-28.749, 2.5, 1.51508),
    (81.065, 9.8, None),  # 5
    (-121.077, 3.8, 1.51508),
    (-51.016, 1.0, None),
    (233.872, 5.5, 1.74969),
    (-75.441, 11.8, None),
    (73.191, 5.5, 1.74969),  # 10
    (-406.367, 10.4, None),
    (217.151, 4.0, 1.74969),
    (-238.979, 1.8, None),
    (68.249, 3.6, 1.74969),
    (-553.879, 4.2, None),  # 15
    (-94.861, 2.8, 1.74969),
    (29.74, 4.2, None),
    (323.347, 4.2, 1.74969),
    (-140.24, 27.536772, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4880299A/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
