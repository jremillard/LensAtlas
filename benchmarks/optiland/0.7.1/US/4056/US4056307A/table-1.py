"""Scan lens made only of cylinder lenses, 241 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-80.4545, 21.4859, 1.81981),  # 1
    (-98.392, 3.8379, None),
    (1288.08, 25.4, 1.81981),
    (-449.778, 49.4792, None),
    (654.439, 35.56, 1.81981),  # 5
    (-460.24, 1.3081, None),
    (203.36, 17.6657, 1.81981),
    (168.93, 100.8888, None),
    (-161.709, 53.1647, 1.81981),
    (-251.0, 0.9398, None),  # 10
    (849.587, 31.75, 1.81981),
    (-1001.64, 42.4155, None),
    (INF, 25.4, 1.81981),
    (INF, 10.2641, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4056307A/table-1")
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
out["fy"] = focal_length(lens)
out["bf"] = focus(lens)
out["image_height_13.5"] = None  # this program cannot calculate it
out["image_height_19.09"] = None  # this program cannot calculate it
out["image_height_23.38"] = None  # this program cannot calculate it
out["image_height_27"] = None  # this program cannot calculate it
print(json.dumps(out))
