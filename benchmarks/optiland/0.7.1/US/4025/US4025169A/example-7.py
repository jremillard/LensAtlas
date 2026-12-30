"""Camera lens, 13 elements, 1 mm, f/1.35. Optiland 0.7.1.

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
    13: (-1.0, -0.013904948, -0.0015325255),
    24: (-1.0, -0.044054084, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.35, 0.09, 1.62),  # 1
    (8.41, 0.01, None),
    (8.41, 0.05, 1.625),
    (1.4, 0.3613, None),
    (4.21, 0.08, 1.625),  # 5
    (1.78, 0.3205, None),
    (-8.41, 0.2109, 1.67),
    (-2.81, 0.0197, None),
    (5.89, 0.088, 1.713),
    (1.108, 0.485, None),  # 10
    (-0.9906, 0.1189, 1.662),
    (-1.2803, 0.1647, None),
    (4.8876, 0.4167, 1.788),
    (-2.2904, 0.2058, None),
    (1.89, 0.371, 1.744),  # 15
    (-13.203, 0.0097, None),
    (5.6822, 0.1554, 1.794),
    (2.1055, 0.6609, None),
    (-3.12, 0.065, 1.805),
    (1.1784, 0.3148, 1.51),  # 20
    (-6.0511, 0.0044, None),
    (10.25, 0.1697, 1.721),
    (-3.4884, 0.0044, None),
    (5.12, 0.196, 1.787),
    (-2.543163, 1.38483, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-7")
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
