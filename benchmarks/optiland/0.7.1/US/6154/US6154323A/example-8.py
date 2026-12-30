"""Compact zoom with a diffractive surface, 39.34 to 101.32 mm, example 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (13.55177, 8.94),
    2: (5.87277, 32.89),
    3: (1.08454, 71.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (81.9415, 9.23105e-05, 8.45423e-07, 3.04438e-10, -4.08688e-11, -2.06011e-13),
    2: (211.926, 0.000188966, 1.45638e-06, 1.50672e-08, -1.93638e-10, 2.1775e-12),
    7: (-35.7756, 2.77722e-05, 7.6538e-07, 4.06301e-09, 5.59848e-11, 0.0),
    8: (-28.146, -8.30191e-06, -1.91275e-07, -4.57137e-10, -1.08375e-10, 0.0),
    9: (-28.1547, -8.33838e-06, -1.90523e-07, -4.64562e-10, -1.084e-10, 0.0),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (101.71139, 2.0, 1.49241),  # 1
        (122.06236, 6.15631, None),
        (561.64371, 1.5, 1.62004),
        (18.20739, 6.83336, 1.52542),
        (-13.60769, 1.0, None),  # 5
        (INF, d6, None),
        (-30.54699, 2.0, 1.49241),
        (-30.0766, 0.0, 1001.0),
        (-30.0775, 5.80226, None),
        (-9.41607, 1.5, 1.51633),  # 10
        (-26.09511, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154323A/example-8")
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
