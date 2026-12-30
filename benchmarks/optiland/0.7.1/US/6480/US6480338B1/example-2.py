"""Thin folded eyepiece for a headset, 19 mm, 32 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.4599e-05, 2.0662e-06, -1.6844e-08, 5.0982e-11),
    3: (0.0, 3.2069e-05, -7.2275e-07, 4.7597e-09, -1.2507e-11),
    4: (0.0, -7.4599e-05, 2.0662e-06, -1.6844e-08, 5.0982e-11),
    6: (0.0, -7.4599e-05, 2.0662e-06, -1.6844e-08, 5.0982e-11),
    7: (0.0, 3.2069e-05, -7.2275e-07, 4.7597e-09, -1.2507e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.5, 1.5168),  # 1
    (-108.995, 4.0, None),
    (-40.689, -4.0, "mirror"),
    (-108.995, -2.5, 1.5168),
    (INF, 2.5, "mirror"),  # 5
    (-108.995, 4.0, None),
    (-40.689, 6.0, 1.4914),
    (23.396, 2.337397, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480338B1/example-2")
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
