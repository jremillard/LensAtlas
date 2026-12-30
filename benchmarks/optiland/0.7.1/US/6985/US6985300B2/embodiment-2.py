"""Camera lens, 6 elements, 3.8 to 13.8 mm, f/2.5 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (16.93, 4.3, -0.505389),
    2: (5.79, 12.2, -1.516666),
    3: (2.78, 20.0, -3.161875),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.5605, 0.00026931, 0.0012997, -0.00039174, -1.7815e-05, 2.6181e-05, -4.9114e-06, 3.9249e-07, -1.1917e-08),
    2: (-2.8816, -0.00018055, 0.0047445, -0.00090074, -9.2402e-06, 2.3146e-05, 1.4186e-07, -6.4828e-07, 5.3255e-08),
    9: (-5.4732, 0.0, 0.0022056, 0.0, -0.00010581, 0.0, 1.5167e-06, 0.0, -3.3931e-07),
    10: (-1.4569, 0.0, 0.0023791, 0.0, 6.9893e-05, 0.0, -9.4182e-08, 0.0, -2.4363e-07),
    11: (-0.24913, 0.0010995, 0.00070219, -6.8719e-05, 7.3954e-05, 3.8732e-07, -7.7511e-07, -3.6338e-08, 3.8138e-08),
    12: (-1.14792, 0.0032421, 0.00018728, 0.00031202, 5.8212e-06, -5.0583e-07, 2.1759e-06, 5.586e-08, -3.1127e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (513.0309, 1.5, 1.75512),  # 1
        (4.8999, 3.5, None),
        (9.4145, 2.43, 1.92286),
        (14.4962, d4, None),
        (INF, 0.4, None),  # 5
        (5.8771, 4.0, 1.72916),
        (-15.8019, 0.64, 1.84666),
        (8.467, 0.1, None),
        (6.3737, 2.44, 1.68893),
        (12.8352, d10, None),  # 10
        (15.8473, 2.0, 1.50869),
        (-20.591, 3.18, None),
        (INF, 1.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985300B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
