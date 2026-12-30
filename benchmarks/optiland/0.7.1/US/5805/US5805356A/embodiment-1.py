"""Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 6.2  # of the object

ROWS = [  # radius, thickness, index
    (INF, 41.3, 1.60101),  # 1
    (INF, 8.0, 1.46674),
    (INF, 0.3, None),
    (INF, 14.0, 1.46674),
    (-65.02, 11.8, 1.7294),  # 5
    (-79.86, 1.3, None),
    (-79.41, 43.08, 1.6443),
    (-120.57, 373.41, None),
    (-500.0, -373.41, "mirror"),
    (-120.57, -43.08, 1.6443),  # 10
    (-79.41, -1.3, None),
    (-79.86, -11.8, 1.7294),
    (-65.02, -14.0, 1.46674),
    (INF, -0.3, None),
    (INF, -8.0, 1.46674),  # 15
    (INF, -41.3, 1.60101),
    (INF, -6.2, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805356A/embodiment-1")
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
