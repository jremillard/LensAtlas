"""Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (24.53, -2.427e-06, -2.82e-09, -4.759e-12),
    6: (24.53, 2.427e-06, 2.82e-09, 4.759e-12),
    8: (24.53, -2.427e-06, -2.82e-09, -4.759e-12),
    13: (24.53, 2.427e-06, 2.82e-09, 4.759e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-117.681, 14.879, 1.807),  # 1
    (-22.026, 3.0, 1.578),
    (37.521, 162.605, 1.792),
    (-37.521, 3.0, 1.578),
    (22.026, 14.879, 1.807),  # 5
    (117.681, 1.0, None),
    (INF, 1.0, None),
    (-117.681, 14.879, 1.807),
    (-22.026, 3.0, 1.578),
    (37.521, 162.605, 1.792),  # 10
    (-37.521, 3.0, 1.578),
    (22.026, 14.879, 1.807),
    (117.681, 1.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993817A/appendix-1h")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
