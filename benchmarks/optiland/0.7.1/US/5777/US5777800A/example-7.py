"""Zoom lens, 5 elements, 39.2 to 130.8 mm, f/5.6 to 10.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (20.0, 7.445993),
    2: (9.97, 36.096322),
    3: (4.3, 90.13672),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.227565, -0.000126466, -2.36079e-06, 1.98548e-09, 0.0, 0.0),
    4: (0.612064, -4.81361e-05, -2.2637e-06, 1.46456e-08, 0.0, 0.0),
    7: (68.1003, 3.58861e-05, -6.83295e-08, 1.69893e-08, -2.48942e-10, 1.18656e-12),
    8: (0.262657, -3.4592e-05, -6.23553e-08, 2.17873e-10, 4.20139e-13, -3.31265e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 1.2, 1.84666),  # 1
        (78.15, 1.2, None),
        (21.126, 2.0, 1.583),
        (20.389, 3.68, None),
        (344.712, 6.0, 1.51633),  # 5
        (-13.266, d6, None),
        (-85.276, 4.5, 1.497),
        (-21.488, 3.51, None),
        (-11.432, 1.5, 1.713),
        (-110.923, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777800A/example-7")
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
