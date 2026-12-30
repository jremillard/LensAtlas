"""Projection system with a concave mirror for printing circuits, same size as the mask. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 33.02  # of the object

ASPHERES = {  # surface: K
    11: (-0.06093758,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.35, 1.47621),  # 1
    (INF, 0.381, None),
    (INF, 144.12214, 1.47621),
    (INF, 0.381, None),
    (-9762.50016, 50.2412, 1.47621),  # 5
    (-178.54676, 0.20574, None),
    (-178.3842, 30.4673, 1.55042),
    (-403.9489, 264.24382, None),
    (-1256.46688, 38.1, 1.65053),
    (-1066.99558, 826.0461, None),  # 10
    (-1389.04726, -826.0461, "mirror"),
    (-1066.99558, -38.1, 1.65053),
    (-1256.46688, -264.24382, None),
    (-403.9489, -30.4673, 1.55042),
    (-178.3842, -0.20574, None),  # 15
    (-178.54676, -50.2412, 1.47621),
    (-9762.50016, -0.381, None),
    (INF, -144.12214, 1.47621),
    (INF, -0.381, None),
    (INF, -6.35, 1.47621),  # 20
    (INF, -33.02, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559629A/illustration-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
