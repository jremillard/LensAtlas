"""Camera lens, 13 elements, 1 mm, f/1.25. Optiland 0.7.1.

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
    17: (-1.0, -0.19841317, -0.021897347),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.592, 0.117052, 1.62299),  # 1
    (1.32769, 0.418691, None),
    (6.22602, 0.117974, 1.62354),
    (1.63444, 0.288116, None),
    (-36.16198, 0.232183, 1.66946),  # 5
    (-2.7897, 0.004672, None),
    (3.77575, 0.089881, 1.71321),
    (1.17608, 0.531844, None),
    (-1.11123, 0.186795, 1.73764),
    (-1.49128, 0.009011, None),  # 10
    (4.2187, 0.41196, 1.7327),
    (-2.04042, 0.013735, None),
    (1.43571, 0.667893, 1.744),
    (4.91662, 0.051485, None),
    (12.5444, 0.10487, 1.75644),  # 15
    (1.34195, 0.322004, None),
    (INF, 0.156762, 1.54814),
    (-3.11895, 0.079336, None),
    (-2.84169, 0.074429, 1.80518),
    (1.69106, 0.320337, 1.51009),  # 20
    (-2.06825, 0.00378, None),
    (-21.43097, 0.171855, 1.71328),
    (-2.4744, 0.004522, None),
    (-30.57726, 0.17609, 1.71368),
    (-1.93341, 1.3776, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-13")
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
