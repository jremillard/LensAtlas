"""Camera lens, 12 elements, 1 mm, f/1.27. Optiland 0.7.1.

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
    14: (-1.0, 0.03155852, -0.010934658),
    19: (-1.0, 0.077432718, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.47176, 0.13078, 1.62299),  # 1
    (1.43597, 0.379206, None),
    (5.0609, 0.119586, 1.57376),
    (1.67312, 0.327155, None),
    (-12.2972, 0.204174, 1.68628),  # 5
    (-2.65889, 0.006045, None),
    (19.9265, 0.079438, 1.48787),
    (1.03249, 0.513494, None),
    (-1.06224, 0.143429, 1.66526),
    (-1.51053, 0.006604, None),  # 10
    (4.80894, 0.310924, 1.75862),
    (-2.33692, 0.486479, None),
    (1.78534, 0.632408, 1.744),
    (-4.53844, 0.14078, None),
    (-5.04251, 0.10496, 1.80975),  # 15
    (1.92364, 0.278537, None),
    (19.36343, 0.075558, 1.80518),
    (1.31773, 0.208427, 1.51009),
    (7.64015, 0.01847, None),
    (6.67422, 0.165331, 1.713),  # 20
    (-3.70201, 0.004403, None),
    (4.36936, 0.216561, 1.78581),
    (-2.11985, 1.37988, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-10")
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
