"""Dyson lithography lens, same size, NA 0.15, field height 78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.404656  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 7.5508  # of the object

ROWS = [  # radius, thickness, index
    (INF, 80.0, 1.619849),  # 1
    (INF, 72.0, 1.469617),
    (-152.349, 65.0, 1.606703),
    (-191.736, 103.0, 1.550556),
    (-324.105, 872.4649, None),  # 5
    (-1197.321, -872.4649, "mirror"),
    (-324.105, -103.0, 1.550556),
    (-191.736, -65.0, 1.606703),
    (-152.349, -72.0, 1.469617),
    (INF, -80.0, 1.619849),  # 10
    (INF, -7.5508, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6879383B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
