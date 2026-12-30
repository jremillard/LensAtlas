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
DISTANCE = 30.48  # of the object

ASPHERES = {  # surface: K
    11: (-0.06824965,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.35, 1.46958),  # 1
    (INF, 0.381, None),
    (INF, 157.48, 1.46958),
    (INF, 0.381, None),
    (-16144.1003, 55.88, 1.46958),  # 5
    (-184.2897, 0.03048, None),
    (-184.33034, 29.8196, 1.55042),
    (-415.44748, 252.08484, None),
    (-1193.41138, 38.1, 1.62244),
    (-979.95486, 826.01562, None),  # 10
    (-1398.09474, -826.01562, "mirror"),
    (-979.95486, -38.1, 1.62244),
    (-1193.41138, -252.08484, None),
    (-415.44748, -29.8196, 1.55042),
    (-184.33034, -0.03048, None),  # 15
    (-184.2897, -55.88, 1.46958),
    (-16144.1003, -0.381, None),
    (INF, -157.48, 1.46958),
    (INF, -0.381, None),
    (INF, -6.35, 1.46958),  # 20
    (INF, -30.48, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559629A/illustration-3")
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
