"""Infrared channel of a reconnaissance camera, 1270 mm F/4, two mirrors and a relay. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 0.0, 0.0, 0.0, 0.0),
    2: (-3.928273, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 2.06879036e-07, -3.7689133e-11, 3.31107253e-15, 0.0),
    17: (0.0, -3.91056018e-08, -8.45973765e-12, 2.72555565e-15, -6.67969631e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-881.55662, -288.20872, "mirror"),  # 1
    (-454.91399, 471.08872, "mirror"),
    (368.3, 7.62, 1.40963),
    (INF, 0.508, None),
    (INF, 78.74, 1.40963),  # 5
    (INF, 15.875, None),
    (INF, 124.46, 3.42541),
    (INF, 2.54, None),
    (133.00202, 15.24, 3.42541),
    (300.05782, 32.00908, None),  # 10
    (-178.5239, 8.89, 4.02437),
    (987.68197, 11.17346, None),
    (-90.85072, 8.89, 2.25183),
    (-255.02616, 1.62052, None),
    (-686.4223, 15.24, 3.42541),  # 15
    (-130.13436, 48.98644, None),
    (1258.0922, 10.16, 2.25183),
    (-257.77698, 23.42642, None),
    (57.08142, 8.89, 2.43314),
    (64.27978, 6.86308, None),  # 20
    (52.51958, 12.7, 2.25183),
    (36.33724, 15.6972, None),
    (INF, 2.9972, 3.42541),
    (INF, 5.8166, None),
    (INF, 30.6578, None),  # 25
    (INF, 1.016, 3.42541),
    (INF, 54.102, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6826358B2/table-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
