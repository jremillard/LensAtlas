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
    (INF, 18.387, None),  # 1
    (-28.368, 2.489, 1.51508),
    (71.718, 6.889, None),
    (-53.394, 9.714, 1.51508),
    (-39.242, 0.012, None),  # 5
    (141.442, 6.156, 1.51508),
    (-52.965, 10.082, None),
    (53.299, 6.927, 1.74969),
    (-386.46, 18.525, None),
    (57.416, 6.637, 1.51508),  # 10
    (-224.512, 1.5, None),
    (-67.889, 2.387, 1.80094),
    (34.006, 6.638, None),
    (200.683, 2.8, 1.74969),
    (-61.727, 30.163788, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4880299A/table-8")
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
