"""Zoom lens, 8 elements, 25.8 to 48.7 mm, f/3.9 to 7.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (9.5, 8.903668),
    2: (1.967, 39.086796),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 1.7374444e-05, 1.2436375e-07, 1.0596746e-09),
    9: (0.0, 6.5104624e-05, 6.0185736e-07, -6.2908577e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (876.511, 1.6, 1.6935),  # 1
        (10.223, 3.248, None),
        (17.37, 5.0, 1.66998),
        (-601.805, 4.462, None),
        (23.359, 3.738, 1.48749),  # 5
        (-9.076, 1.4, 1.84666),
        (-13.008, 2.295, None),
        (-17.208, 1.4, 1.58913),
        (-13.818, d9, None),
        (-19.603, 2.521, 1.80518),  # 10
        (-13.686, 3.508, None),
        (-11.315, 1.35, 1.834),
        (-19.287, 1.078, None),
        (-15.881, 1.4, 1.834),
        (-48.825, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5280390A/example-6")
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
print(json.dumps(out))
