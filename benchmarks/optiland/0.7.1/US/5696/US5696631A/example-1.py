"""Unit magnification lithography lens for 248 nm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 125.0  # of the object

ROWS = [  # radius, thickness, index
    (-621.447, 6.8, 1.50832),  # 1
    (-123.233, 0.68, None),
    (142.712, 12.0, 1.50832),
    (-202.829, 8.37, None),
    (115.747, 8.49, 1.50832),  # 5
    (609.474, 0.5, None),
    (70.825, 9.66, 1.50832),
    (132.376, 31.158, None),
    (-3051.5, 12.0, 1.50832),
    (31.279, 4.565, None),  # 10
    (INF, 4.565, None),
    (-31.279, 12.0, 1.50832),
    (3051.5, 31.158, None),
    (-132.376, 9.66, 1.50832),
    (-70.825, 0.5, None),  # 15
    (-609.474, 8.49, 1.50832),
    (-115.747, 8.37, None),
    (202.829, 12.0, 1.50832),
    (-142.712, 0.68, None),
    (123.233, 6.8, 1.50832),  # 20
    (621.447, 125.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5696631A/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
