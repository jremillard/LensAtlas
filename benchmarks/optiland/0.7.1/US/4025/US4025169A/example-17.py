"""Camera lens, 11 elements, 1 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    9: (-1.0, -0.0018682513),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.37508, 0.156624, 1.67758),  # 1
    (1.81527, 0.229605, None),
    (5.13335, 0.251159, 1.70684),
    (-7.48648, 0.540079, None),
    (3.09067, 0.104627, 1.78831),  # 5
    (0.98321, 1.108094, None),
    (-1.05451, 1.006475, 1.60156),
    (-1.8955, 0.046315, None),
    (7.53207, 0.493897, 1.64987),
    (-3.57956, 0.003475, None),  # 10
    (2.2279, 0.464257, 1.57938),
    (8.61454, 0.346597, None),
    (4.03619, 0.144828, 1.80797),
    (1.76905, 0.327984, None),
    (25.48305, 0.118495, 1.80518),  # 15
    (1.85408, 0.543889, 1.49541),
    (-4.65393, 0.002205, None),
    (3.29999, 0.266631, 1.69932),
    (-139.3801, 0.002272, None),
    (2.08234, 0.382252, 1.60202),  # 20
    (INF, 1.6703, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-17")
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
