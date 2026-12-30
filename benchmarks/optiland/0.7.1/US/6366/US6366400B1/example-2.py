"""Folded eyepiece with relay lens for a head-mounted display, field 110 degrees, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.05814e-07, -1.08683e-09, 1.74454e-12, -1.0265e-15),
    6: (0.0, 5.05814e-07, -1.08683e-09, 1.74454e-12, -1.0265e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 16.0, None),  # 1
    (-159.812, 2.5, 1.516),
    (-310.915, 17.5, None),
    (-39.233, -17.5, "mirror"),
    (-310.915, 17.5, "mirror"),  # 5
    (-39.233, 9.0, 1.4914),
    (-40.898, 0.1, None),
    (65.853, 35.685, 1.8484),
    (-29.992, 1.358, None),
    (-17.145, 1.2, 1.7985),  # 10
    (69.284, 0.206, None),
    (91.614, 3.904, 1.7545),
    (-30.686, 0.1, None),
    (133.926, 3.062, 1.7545),
    (-57.212, 0.1, None),  # 15
    (44.381, 16.78, 1.4875),
    (-56.598, 0.1, None),
    (24.701, 12.705, 1.7125),
    (49.723, 0.1, None),
    (25.458, 5.6, 1.757),  # 20
    (35.671, 5.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366400B1/example-2")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
