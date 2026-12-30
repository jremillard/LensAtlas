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
DISTANCE = 13.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 43.3, 1.60101),  # 1
    (INF, 7.0, 1.46674),
    (INF, 0.3, None),
    (INF, 14.5, 1.46674),
    (-68.58, 9.0, 1.7294),  # 5
    (-93.81, 7.2, None),
    (-92.62, 36.83, 1.6443),
    (-120.75, 224.94, None),
    (600.0, 10.0, 1.7294),
    (599.06, 140.0, None),  # 10
    (-500.0, -140.0, "mirror"),
    (599.06, -10.0, 1.7294),
    (600.0, -224.94, None),
    (-120.75, -36.83, 1.6443),
    (-92.62, -7.2, None),  # 15
    (-93.81, -9.0, 1.7294),
    (-68.58, -14.5, 1.46674),
    (INF, -0.3, None),
    (INF, -7.0, 1.46674),
    (INF, -43.3, 1.60101),  # 20
    (INF, -13.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805356A/embodiment-4")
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
