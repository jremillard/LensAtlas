"""Zoom lens, 6 elements, 3.99 to 11.26 mm, f/3 to 6.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d6, d13, d15
    1: (0.9162, 11.3476, 0.9026, 5.551),
    2: (1.4108, 5.8048, 7.9812, 3.523),
    3: (1.6509, 0.9839, 14.4037, 1.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000365693, -2.1566e-05, 3.69722e-06, -1.6974e-07),
    9: (0.0, -0.00089129, -9.8902e-05, 1.03991e-05, -8.0881e-07),
    10: (0.0, 0.000587821, -0.0001279, 1.59952e-05, -1.1136e-06),
    14: (0.0, -0.00013446, -0.00011594, 3.0487e-06, -7.4868e-07),
    15: (0.0, 7.98624e-05, -5.1487e-05, -7.3157e-06, -5.7882e-08),
}  # fmt: skip


def rows(d4, d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-11.617, 0.3, 1.883),  # 1
        (6.969, 0.651, None),
        (INF, 4.2, 1.8348),
        (INF, d4, None),
        (-20.254, 0.93, 1.7144),  # 5
        (-7.945, d6, None),
        (INF, 0.0, None),
        (INF, 0.751, None),
        (5.704, 3.491, 1.4875),
        (-8.075, 0.115, None),  # 10
        (6.347, 2.263, 1.497),
        (-22.216, 0.436, 1.9036),
        (4.195, d13, None),
        (17.26, 1.596, 1.5253),
        (-10.973, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9829688B2/embodiment-2")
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
