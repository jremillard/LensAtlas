"""US7646533B2/table-9: catadioptric microscope objective, 12 elements, 12.002 mm, NA 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1  # not given here
EPD = 23.284

ROWS = [  # radius, thickness, index
    (122.274, 3.75, 1.499683),  # 1
    (21.831, 6.0, None),
    (201.419, 6.0, 1.499683),
    (-95.809, 0.3, None),
    (57.148, 6.75, 1.499683),  # 5
    (-459.787, 0.3, None),
    (27.916, 4.0, 1.499683),
    (22.298, 11.408, None),
    (-21.925, 5.0, 1.499683),
    (-21.671, 17.531, None),  # 10
    (-63.955, 6.0, 1.499683),
    (-31.122, 0.1, None),
    (INF, 0.0, None),
    (150.035, 6.0, 1.499683),
    (-53.788, 2.965, None),  # 15
    (-29.055, 5.0, 1.499683),
    (-26.898, 9.384, None),
    (24.585, 6.0, 1.499683),
    (-80.461, 5.999, None),
    (INF, 30.59, None),  # 20
    (-424.22, 6.0, 1.499683),
    (-401.074, 4.086, None),
    (325.485, 14.718, 1.499683),
    (INF, -14.718, "mirror"),
    (325.485, -4.086, None),  # 25
    (-401.074, -6.0, 1.499683),
    (-424.22, -30.59, None),
    (64.605, 30.59, "mirror"),
    (-424.22, 6.0, 1.499683),
    (-401.074, 4.086, None),  # 30
    (325.485, 14.718, 1.499683),
    (INF, 0.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7646533B2/table-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            material = "mirror"
        else:
            material = IdealMaterial(index) if index else "air"
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=material,
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(paraxial_focus(lens))
print(json.dumps(out))
