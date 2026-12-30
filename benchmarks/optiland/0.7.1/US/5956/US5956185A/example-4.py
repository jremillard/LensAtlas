"""Zoom lens, 11 elements, 39.127 to 87.01 mm, f/2.9 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (4.5881, 15.2116, 7.828),
    2: (18.2995, 1.0059, 52.292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.18102275, 5.124086557e-05, 7.66142725e-08, 1.933346358e-09, -6.058939912e-12),
}  # fmt: skip


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-27.4, 1.81, 1.84666),  # 1
        (-41.385, 0.1, None),
        (-721.8, 2.09, 1.56907),
        (-32.703, d4, None),
        (-34.608, 0.8, 1.62299),  # 5
        (10.157, 4.8, 1.81474),
        (100.0, 1.81, None),
        (-32.74, 4.0, 1.6727),
        (-82.622, 0.15, None),
        (275.667, 3.11, 1.583313),  # 10
        (-27.255, 0.12, None),
        (-519.1, 4.71, 1.56907),
        (-12.466, 1.08, 1.84666),
        (-20.142, d14, None),
        (-1850.0, 2.64, 1.84666),  # 15
        (-45.11, 0.25, None),
        (-180.784, 1.2, 1.8042),
        (43.88, 7.44, None),
        (-19.567, 1.2, 1.8042),
        (-51.071, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956185A/example-4")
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
