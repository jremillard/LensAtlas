"""Zoom lens, 12 elements, 39.31 to 101.13 mm, f/4.5 to 6.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21, d25
    1: (2.789, 16.795, 9.999649),
    2: (10.625, 8.959, 27.1908),
    3: (16.76, 2.824, 53.38064),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 2.2698e-06, 6.3356e-09, 5.7551e-10, -1.4016e-11),
    22: (0.0, 5.1371e-06, 2.5597e-08, -1.8476e-10, 9.1085e-13),
}  # fmt: skip


def rows(d6, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (513.356, 1.65, 1.8554),  # 1
        (31.7925, 1.1, None),
        (44.9038, 3.48, 1.61272),
        (731.3631, 0.2, None),
        (27.9426, 5.1985, 1.56873),  # 5
        (-101.7828, d6, None),
        (-33.1022, 1.6, 1.7859),
        (24.2951, 0.6406, None),
        (30.1943, 2.6079, 1.78472),
        (-66.5863, 1.9802, None),  # 10
        (-40.211, 2.0, 1.691),
        (-59.9299, 4.5307, None),
        (INF, 3.6596, None),
        (-120.2869, 2.8357, 1.65128),
        (-30.008, 0.3311, None),  # 15
        (36.7943, 3.9213, 1.61484),
        (-32.7555, 1.0764, None),
        (-20.3083, 1.5365, 1.74),
        (30.6552, 1.0875, None),
        (38.7742, 4.0885, 1.61272),  # 20
        (-20.4332, d21, None),
        (-31.3185, 3.6788, 1.78472),
        (-18.181, 1.6503, None),
        (-16.2922, 1.7821, 1.7725),
        (125.1181, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854682A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
