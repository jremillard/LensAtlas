"""Zoom lens, 5 elements, 28.8 to 77.6 mm, f/4.8 to 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (8.197, 6.948),
    2: (3.666, 23.116),
    3: (0.91, 49.598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00010722, 2.7052e-06, -2.1292e-08, -2.7466e-11),
    8: (0.0, 6.0721e-05, 1.203e-06, -1.3046e-08, 1.3242e-10),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-12.373, 1.4, 1.84666),  # 1
        (-22.5163, 0.5, None),
        (14.5794, 2.3, 1.57501),
        (48.1505, 1.072, None),
        (INF, 1.5, None),  # 5
        (40.7368, 3.0, 1.58313),
        (-16.6662, d7, None),
        (-99.829, 2.3, 1.58423),
        (-83.3333, 5.083, None),
        (-9.6, 1.45, 1.7725),  # 10
        (-39.4624, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6707618B2/embodiment-1")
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
