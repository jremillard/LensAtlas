"""Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 6.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 40.0, 1.7294),  # 1
    (INF, 15.5, 1.52667),
    (-54.27, 32.65, 1.6443),
    (-77.46, 2.0, None),
    (-78.69, 34.23, 1.7294),  # 5
    (-124.94, 323.54, None),
    (-452.0, -323.54, "mirror"),
    (-124.94, -34.23, 1.7294),
    (-78.69, -2.0, None),
    (-77.46, -32.65, 1.6443),  # 10
    (-54.27, -15.5, 1.52667),
    (INF, -40.0, 1.7294),
    (INF, -6.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805356A/embodiment-2")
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
