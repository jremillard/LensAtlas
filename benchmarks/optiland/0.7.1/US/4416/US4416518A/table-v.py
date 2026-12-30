"""Zoom lens, 6 elements, 7 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.696979, -5.38859e-06, -9.03598e-09, 3.92014e-12),
    3: (-1.13548, -9.8821e-07, -1.03273e-09, 1.46391e-12),
    5: (-0.975088, 1.30489e-06, -3.89438e-10, -6.31723e-13),
    8: (-0.152017, -1.14601e-05, 9.99829e-08, -8.14572e-10),
    9: (-0.710788, -1.99591e-05, 2.71237e-08, 1.99891e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.852, 6.3, 1.677623),  # 1
    (17.997, 31.4, None),
    (31.08, 10.395, 1.622857),
    (403.858, 1.1, None),
    (50.717, 9.458, 1.622857),  # 5
    (-279.735, 1.75, None),
    (-33.369, 0.866, 1.622857),
    (21.567, 52.4, None),
    (18.083, 5.662, 1.622857),
    (-10.914, 0.396, 1.812529),  # 10
    (-21.976, 22.19, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4416518A/table-v")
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
