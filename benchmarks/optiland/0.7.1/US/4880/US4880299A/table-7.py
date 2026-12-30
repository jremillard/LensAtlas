"""Laser scanning lens, 7 elements, 50 mm, f/3. Optiland 0.7.1.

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
    (INF, 20.42, None),  # 1
    (-29.253, 2.5, 1.51508),
    (81.494, 5.82, None),
    (-56.324, 7.408, 1.51508),
    (-39.509, 0.012, None),  # 5
    (115.612, 5.414, 1.51508),
    (-54.138, 9.995, None),
    (57.246, 6.927, 1.61052),
    (-292.997, 16.896, None),
    (67.687, 6.637, 1.74969),  # 10
    (-350.764, 3.153, None),
    (-74.159, 2.387, 1.51508),
    (28.396, 4.811, None),
    (229.052, 2.58, 1.74969),
    (-103.592, 31.563631, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4880299A/table-7")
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
