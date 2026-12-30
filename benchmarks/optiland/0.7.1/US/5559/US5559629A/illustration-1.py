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
    11: (-0.08741893,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.35, 1.46958),  # 1
    (INF, 0.381, None),
    (INF, 157.48, 1.46958),
    (INF, 0.381, None),
    (INF, 55.88, 1.46958),  # 5
    (-189.8777, 1.16332, None),
    (-189.73038, 25.4, 1.55042),
    (-423.62374, 229.54742, None),
    (-1551.6733, 38.1, 1.65053),
    (-1193.27168, 829.62242, None),  # 10
    (-1374.07396, -829.62242, "mirror"),
    (-1193.27168, -38.1, 1.65053),
    (-1551.6733, -229.54742, None),
    (-423.62374, -25.4, 1.55042),
    (-189.73038, -1.16332, None),  # 15
    (-189.8777, -55.88, 1.46958),
    (INF, -0.381, None),
    (INF, -143.51, 1.46958),
    (INF, -0.381, None),
    (INF, -10.16, 1.46958),  # 20
    (3063.93342, -3.64236, None),
    (3030.30382, -10.16, 1.46958),
    (INF, -29.34462, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559629A/illustration-1")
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
