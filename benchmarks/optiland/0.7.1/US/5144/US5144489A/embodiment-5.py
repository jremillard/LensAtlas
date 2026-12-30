"""Zoom lens, 10 elements, 30.801 to 78.504 mm, f/4.1 to 10.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (12.0097, 3.99025),
    2: (5.2988, 22.057198),
    3: (1.3903, 48.882258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -3.123e-06, 7.469e-08, -5.197e-10, 9.731e-13),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (22.7, 3.3, 1.6172),  # 1
        (41.685, 2.6, None),
        (-31.923, 2.0, 1.84042),
        (12.161, 8.6, 1.58144),
        (-41.581, 0.6, None),  # 5
        (27.721, 2.4, 1.65844),
        (INF, 0.5, None),
        (INF, 3.6, 1.54739),
        (-11.053, 1.7, 1.86074),
        (-17.203, 2.46, None),  # 10
        (INF, 1.2, 1.75692),
        (-99.156, d12, None),
        (-20.2, 3.3, 1.80218),
        (-13.351, 2.5, None),
        (-12.371, 1.2, 1.78797),  # 15
        (-26.547, 3.1, None),
        (-13.814, 1.3, 1.62041),
        (-56.3, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
