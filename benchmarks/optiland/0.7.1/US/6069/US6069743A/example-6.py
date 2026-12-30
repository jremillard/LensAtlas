"""Zoom lens, 9 elements, 5 to 59.99 mm, f/2.88 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d13, d14, d16, d19, d23
    1: (1.0, 23.697, 2.111, 8.655, 5.865, 1.739007),
    2: (14.797, 9.9, 1.0, 6.586, 9.045, 1.746306),
    3: (23.697, 1.0, 1.0, 10.966, 4.665, 1.734613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.32083e-10, 6.04192e-14, -3.02923e-17, 0.0),
    15: (0.0, -0.00010271, 7.6575e-06, -8.0742e-07, 3.0263e-08),
    19: (0.0, 0.00012022, 2.4095e-06, -2.4794e-07, 7.0069e-09),
}  # fmt: skip


def rows(d7, d13, d14, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (87.371, 1.4, 1.84666),  # 1
        (35.26612, 0.0, 1001.0),
        (35.26663, 1.0, None),
        (36.752, 6.0, 1.734),
        (-257.305, 0.15, None),  # 5
        (27.663, 3.6, 1.713),
        (78.857, d7, None),
        (58.825, 0.9, 1.83481),
        (8.6, 3.6, None),
        (-17.36, 0.9, 1.62041),  # 10
        (8.374, 0.5, None),
        (9.515, 2.5, 1.84666),
        (40.938, d13, None),
        (INF, d14, None),
        (12.73, 2.5, 1.48749),  # 15
        (1199.045, d16, None),
        (13.05, 0.9, 1.84666),
        (6.755, 7.0, 1.6968),
        (-54.284, d19, None),
        (INF, 2.0, 1.54771),  # 20
        (INF, 1.0, None),
        (INF, 1.0, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069743A/example-6")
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
