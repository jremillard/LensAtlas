"""Tube lens for wafer inspection at 266 nm, 153 mm, weakest position of a zoom. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-1002.31432, 7.0, 1.49968),  # 1
    (-140.48005, 192.59159, None),
    (127.96246, 10.0, 1.49968),
    (1694.87685, 423.59936, None),
    (58.02517, 8.0, 1.49968),  # 5
    (-126.9934, 1.00992, None),
    (34.98956, 17.94389, 1.49968),
    (136.51285, 2.2823, None),
    (-132.38435, 3.12463, 1.49968),
    (20.90456, 5.07104, None),  # 10
    (-25.78032, 10.53393, 1.49968),
    (-27.58716, 148.87138, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136159B2/table-9")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
