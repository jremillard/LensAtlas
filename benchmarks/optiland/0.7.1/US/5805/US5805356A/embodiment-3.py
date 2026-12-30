"""Unit magnification lithography lens with a concave mirror (Dyson type), NA 0.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 11.41  # of the object

ROWS = [  # radius, thickness, index
    (INF, 49.39, 1.60101),  # 1
    (INF, 7.98, 1.46674),
    (INF, 0.34, None),
    (INF, 16.54, 1.46674),
    (-76.02, 10.27, 1.7294),  # 5
    (-98.3, 8.21, None),
    (-98.07, 27.21, 1.6443),
    (-138.44, 408.88, None),
    (-339.6, 11.41, 1.7294),
    (-342.27, 14.29, None),  # 10
    (-570.31, -14.29, "mirror"),
    (-342.27, -11.41, 1.7294),
    (-339.6, -408.88, None),
    (-138.44, -27.21, 1.6443),
    (-98.07, -8.21, None),  # 15
    (-98.3, -10.27, 1.7294),
    (-76.02, -16.54, 1.46674),
    (INF, -0.34, None),
    (INF, -7.98, 1.46674),
    (INF, -49.39, 1.60101),  # 20
    (INF, -11.41, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805356A/embodiment-3")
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
