"""Relay lens at natural size, NA 0.32, for deep red light. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 1.01  # of the object

ROWS = [  # radius, thickness, index
    (INF, 12.7, 1.512797),  # 1
    (INF, 3.3, None),
    (-500.24596, 4.0, 1.79093),
    (77.32817, 18.5, None),
    (-294.33699, 12.0, 1.728609),  # 5
    (-87.59558, 31.2, None),
    (-354.84245, 21.0, 1.706538),
    (-78.9094, 0.3, None),
    (82.10719, 20.0, 1.706538),
    (-734.20847, 0.3, None),  # 10
    (57.23681, 18.0, 1.584404),
    (-186.621, 4.0, 1.79093),
    (37.52125, 13.7, None),
    (INF, 13.7, None),
    (-37.52125, 4.0, 1.79093),  # 15
    (186.621, 18.0, 1.584404),
    (-57.23681, 0.3, None),
    (734.20847, 20.0, 1.706538),
    (-82.10719, 0.3, None),
    (78.9094, 21.0, 1.706538),  # 20
    (354.84245, 31.2, None),
    (87.59558, 12.0, 1.728609),
    (294.33699, 18.5, None),
    (-77.32817, 4.0, 1.79093),
    (500.24596, 3.3, None),  # 25
    (INF, 12.7, 1.512797),
    (INF, 1.01, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5886835A/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["total_length"] = None  # this program cannot calculate it
print(json.dumps(out))
