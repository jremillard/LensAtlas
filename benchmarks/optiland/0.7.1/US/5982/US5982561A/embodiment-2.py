"""Relay viewfinder for a single-lens reflex camera, 6 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.908, -0.000219, 5.37e-06, 0.0),
    7: (0.123, 0.000173, 1.99e-06, -5.67e-10),
    9: (-1.727, 0.0, 0.0, 0.0),
    11: (-85.865, 3.91e-05, -6.06e-07, 1.21e-09),
    13: (-2.619, -1.12e-05, 2.29e-07, -5.53e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.1959, 2.8, 1.493),  # 1
    (-13.3333, 0.4, None),
    (-12.915, 1.0, 1.626),
    (11.4129, 1.6, None),
    (INF, 5.4, None),  # 5
    (20.2211, 3.8, 1.527),
    (-9.898, 20.8438, None),
    (INF, 16.1543, None),
    (25.0, 6.0, 1.527),
    (-28.5714, 6.80051, None),  # 10
    (48.662, 3.8, 1.716),
    (-26.3797, 2.84319, None),
    (-21.182, 1.0, 1.757),
    (-134.573, 15.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5982561A/embodiment-2")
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
out["eyepiece"] = focal_length(build(ROWS[8:14], first=9))
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
