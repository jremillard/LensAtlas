"""Camera lens, 12 elements, 1 mm, f/1.25. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    14: (-1.0, 0.038647311, -0.0060783773),
    19: (-1.0, 0.11772204, 0.0067391168),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.47226, 0.110822, 1.62299),  # 1
    (1.39191, 0.386569, None),
    (7.23358, 0.11306, 1.744),
    (1.74031, 0.314181, None),
    (-9.78625, 0.201867, 1.80518),  # 5
    (-2.49382, 0.004851, None),
    (2.08322, 0.097762, 1.713),
    (1.14642, 0.667914, None),
    (-1.27713, 0.117911, 1.7283),
    (-2.00964, 0.009328, None),  # 10
    (5.82914, 0.554481, 1.5725),
    (-1.5962, 0.00597, None),
    (1.42266, 0.493286, 1.744),
    (26.75841, 0.070896, None),
    (2.94259, 0.10709, 1.7552),  # 15
    (1.34296, 0.531346, None),
    (-2.51162, 0.144031, 1.80518),
    (1.1631, 0.304106, 1.53996),
    (-9.12969, 0.016791, None),
    (20.38444, 0.162314, 1.744),  # 20
    (-4.00969, 0.003731, None),
    (6.35608, 0.228733, 1.78831),
    (-1.83008, 1.37634, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-14")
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
