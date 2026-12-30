"""Zoom lens, 8 elements, 38.9 to 131 mm, f/5.52 to 12.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d16
    1: (2.0, 9.71, 7.095895),
    2: (6.44212, 5.01726, 22.612279),
    3: (10.56895, 0.95, 54.26418),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.9607e-06, -7.3702e-08, 1.4985e-09, -1.4135e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 4.3785e-05, -2.2319e-06, 2.7917e-08, -2.5374e-10),
    11: (0.0, 0.00012373, -3.415e-06, 1.2137e-07, -1.2989e-09),
    15: (0.0, 2.8188e-05, 1.0906e-06, -1.1822e-08, 1.0684e-10),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (10.9328, 2.5, 1.48749),  # 1
        (-39.2551, 0.1, None),
        (-42.3641, 1.0, 1.8044),
        (79.7481, d4, None),
        (-16.1092, 1.1765, 1.788),  # 5
        (-21.3362, 0.735, None),
        (INF, 1.7308, None),
        (29.5907, 0.3504, 1.7859),
        (9.8792, 3.3513, 1.57099),
        (-17.8029, d10, None),  # 10
        (-8.7279, 0.75, 1.7725),
        (-52.0458, 0.0, None),
        (-52.0458, 3.88, 1.72825),
        (-13.6204, 0.45, None),
        (-11.6124, 1.5, 1.7725),  # 15
        (-32.3823, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-2")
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
