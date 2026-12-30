"""Converter lens, 15 elements, 68.434 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 0.00017718, 1.1671e-06, -3.7998e-08, 4.248e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (108.52521, 2.7, 1.80518),  # 1
    (66.741, 10.3, 1.497),
    (-666.92125, 0.3, None),
    (41.17624, 10.3, 1.497),
    (113.28839, 42.68506, None),  # 5
    (-275.5622, 2.7, 1.68893),
    (-27.508, 1.5, 1.83481),
    (12.2878, 3.2, 1.72151),
    (43.63601, 4.0, None),
    (INF, 1.0, 1.5168),  # 10
    (INF, 3.03473, None),
    (24.48279, 1.3, 1.804),
    (9.03807, 2.75, None),
    (-64.22243, 1.1, 1.62041),
    (16.64281, 0.6, None),  # 15
    (13.25307, 2.5, 1.84666),
    (31.08525, 3.01286, None),
    (INF, 1.0, None),
    (25.87268, 2.2, 1.804),
    (-53.10268, 0.2, None),  # 20
    (10.85583, 3.9, 1.6393),
    (-16.3258, 4.0, 1.7847),
    (8.29724, 0.9, None),
    (104.53267, 1.95, 1.48749),
    (-30.45893, 4.45, None),  # 25
    (16.98763, 2.25, 1.8044),
    (41.36981, 20.53954, None),
    (132.1518, 2.5, 1.60602),
    (-36.47286, 1.0, None),
    (INF, 2.76, 1.458504),  # 30
    (INF, 1.441, None),
    (INF, 0.5, 1.5168),
    (INF, 1.328, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6424465B1/embodiment-3")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
