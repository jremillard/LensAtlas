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
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.9533, 5.644e-08, 3.912e-12, 1.879e-16, -3.003e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (107.15, 6.9, 1.606),  # 1
    (-110.73, 21.91, None),
    (25.28, 7.06, 1.487),
    (-26.03, 1.62, 1.883),
    (44.93, 5.55, None),  # 5
    (INF, 5.17, None),
    (3895.3, 4.45, 1.658),
    (-29.83, 1.94, None),
    (80.18, 2.0, 1.729),
    (29.05, 8.0, 1.595),  # 10
    (-50.21, 6.0, None),
    (-31.53, 2.54, 1.806),
    (-119.24, 14.7, None),
    (-33.57, 6.76, 1.613),
    (-29.24, 172.8, None),  # 15
    (-107.3, -146.53, "mirror"),
    (306.07, 117.03, "mirror"),
    (395.56, -432.4, "mirror"),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11079579B2/example-1")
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
