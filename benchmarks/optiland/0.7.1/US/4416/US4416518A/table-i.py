"""Zoom lens, 9 elements, 7.95 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.42139, -0.000168578, 2.73671e-06, -6.58215e-08, 5.4659e-10),
    8: (-1.07632, -1.89696e-05, 3.04327e-07, -5.0192e-09, 2.90044e-11),
    10: (-2.90598, -2.27969e-05, -1.91999e-07, 1.14049e-09, -1.55755e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (111.111, 2.962, 1.704485),  # 1
    (43.91, 11.099, 1.622857),
    (876.647, 0.05, None),
    (53.395, 6.503, 1.622857),
    (129.296, 2.936, None),  # 5
    (-17.988, 1.113, 1.591288),
    (8.261, 1.896, None),
    (35.029, 3.542, 1.550192),
    (-39.013, 59.841, None),
    (25.384, 2.982, 1.654137),  # 10
    (-62.563, 7.889, None),
    (309.102, 3.025, 1.622857),
    (-18.23, 0.05, None),
    (-68.031, 0.802, 1.812529),
    (13.76, 1.032, None),  # 15
    (25.702, 2.726, 1.622857),
    (-30.82, 22.14, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4416518A/table-i")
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
