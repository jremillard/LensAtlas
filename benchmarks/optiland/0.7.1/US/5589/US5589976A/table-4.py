"""Telescope with a rear converter, 1.30 times. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.1, -0.001086, 7.2865e-05, -1.3566e-06),
    9: (0.0, -0.0039279, 0.00013837, -1.7565e-06),
    10: (-0.895, -0.0002967, -9.1e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (46.478, 4.6, 1.51633),  # 1
    (-34.85, 1.5, 1.62004),
    (-139.15, 24.0, None),
    (INF, 30.0, 1.56883),
    (INF, 1.5, None),  # 5
    (INF, 30.0, 1.56883),
    (INF, 8.86, None),
    (-8.277, 4.5, 1.49176),
    (-100.0, 6.76, None),
    (57.904, 1.6, 1.58547),  # 10
    (8.96, 7.15, 1.49176),
    (-13.73, 0.3, None),
    (17.093, 5.12, 1.48749),
    (-17.903, 10.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5589976A/table-4")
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
out["f_objective"] = focal_length(build(ROWS[0:3], first=1))
out["f_objective_converter"] = focal_length(build(ROWS[0:9], first=1))
print(json.dumps(out))
