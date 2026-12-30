"""Zoom lens of a digital camera with a field lens and a cover plate, f = 6.73 to 18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (13.6456, 15.0257, 1.036),
    2: (4.4686, 20.5176, 1.1311),
    3: (0.122, 27.6764, 1.0701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000241, -2.7449e-06, 1.4345e-07, 1.468e-08),
    4: (0.0, -0.000359, -1.5485e-05, 8.8996e-07, -2.6341e-08),
    12: (0.0, -0.000739, -9.4986e-05, 9.3341e-06, -1.4616e-07),
    13: (0.0, 0.000576, -7.4944e-06, -2.5618e-06, 3.4164e-07),
    14: (0.0, -0.003952, 0.000526, -3.4852e-05, 8.4331e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (23.0797, 0.9, 1.622861),  # 1
        (5.281015, 1.8, None),
        (15.070017, 2.3, 1.590088),
        (-43.686384, 0.9, None),
        (-9.701923, 0.9, 1.48914),  # 5
        (-138.786507, d6, None),
        (INF, 0.811253, None),
        (8.584438, 1.696788, 1.518721),
        (176.4456, 2.8056, None),
        (-9.582165, 0.8, 1.704439),  # 10
        (17.478984, 0.30765, None),
        (7.684152, 2.4, 1.492067),
        (-6.297309, d13, None),
        (47.852306, 1.0, 1.590088),
        (INF, 0.0, None),  # 15
        (INF, 0.55, 1.524582),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6373640B1/table-13")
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
