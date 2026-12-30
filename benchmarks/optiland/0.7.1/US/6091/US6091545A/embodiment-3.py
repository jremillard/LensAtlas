"""Viewfinder with a mirrored-in frame. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 9.285e-05, 0.0),
    3: (0.0, 0.0002106, 0.0),
    6: (0.0, 0.0005266, 1.53e-05),
    8: (0.0, 0.0003137, -1.093e-06),
    11: (0.0, -5.216e-05, 0.0),
    14: (0.0, 3.525e-05, -8.281e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-32.53, 1.5, 1.49176),  # 1
    (7.5, 8.33, None),
    (8.79, 2.8, 1.49176),
    (-8.63, 0.2, None),
    (-10.63, 1.5, 1.58547),  # 5
    (-28.44, 20.05, None),
    (11.27, 3.37, 1.49176),
    (-40.71, 9.23, None),
    (INF, 21.7, 1.49176),
    (INF, 0.2, None),  # 10
    (17.16, 2.5, 1.49176),
    (28.63, 9.0, None),
    (INF, 2.6, 1.49176),
    (-17.92, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6091545A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_eyepiece"] = focal_length(build(ROWS[10:14], first=11))
out["diopter"] = None  # this program cannot calculate it
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
