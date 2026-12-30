"""Zoom lens, 6 elements, 39.33 to 101.33 mm, f/4.66 to 9.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (17.20936, 8.619345),
    2: (8.27679, 31.732008),
    3: (2.7119, 68.830411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.1639, -0.00013336, -2.082e-07, -1.9217e-09, 5.7442e-11),
    4: (-0.0675, -8.6345e-05, 2.7806e-07, -2.0476e-09, 7.3824e-11),
    9: (0.0, 3.4624e-05, 1.0551e-07, 1.9772e-09, -1.1562e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (27.6322, 1.5, 1.6968),  # 1
        (18.1887, 1.769, None),
        (30.771, 2.0, 1.49241),
        (34.4125, 6.39, None),
        (47.9248, 3.0342, 1.84666),  # 5
        (20.1108, 7.3682, 1.60729),
        (-17.7621, 1.0, None),
        (INF, d8, None),
        (-102.8261, 3.6, 1.57501),
        (-28.7961, 4.4758, None),  # 10
        (-12.5451, 1.6, 1.6968),
        (-144.4459, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808812A/embodiment-1")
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
