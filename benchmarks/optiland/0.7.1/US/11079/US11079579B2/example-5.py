"""Projection system with three curved mirrors, 8 lenses, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.94  # no value depends on it

ASPHERES = {  # surface: K, A4
    16: (-1.007, 3.622e-08),
    18: (-21.17, 9.184e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (377.81, 6.0, 1.762),  # 1
    (-90.56, 23.82, None),
    (36.5, 6.0, 1.497),
    (-27.76, 2.25, 1.834),
    (63.19, 8.64, None),  # 5
    (INF, 5.0, None),
    (149.81, 2.9, 1.593),
    (-34.36, 3.55, None),
    (50.89, 3.0, 1.834),
    (27.21, 6.01, 1.497),  # 10
    (-89.56, 7.32, None),
    (-34.32, 2.0, 1.728),
    (-55.55, 17.43, None),
    (-25.36, 2.96, 1.728),
    (-25.4, 139.97, None),  # 15
    (-92.71, -102.08, "mirror"),
    (473.05, 72.26, "mirror"),
    (378.03, -350.7, "mirror"),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079579B2/example-5")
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
