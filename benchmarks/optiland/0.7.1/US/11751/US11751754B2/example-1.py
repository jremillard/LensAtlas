"""Endoscope objective, 11 elements, 0.97 to 1.11 mm, f/3.999 to 4.509. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.048  # no value depends on it

POSITIONS = {  # d10, d14
    1: (1.92279, 0.2105),
    2: (0.607, 1.52629),
}


def rows(d10, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.307, 1.883),  # 1
        (1.3507, 0.7487, None),
        (-5.3426, 0.307, 1.883),
        (2.1305, 1.1027, 1.48749),
        (-2.5097, 0.3947, None),  # 5
        (-7.6146, 0.3688, 1.883),
        (1.7945, 1.1137, 1.80518),
        (-4.539, 0.6058, None),
        (-3.721, 0.5702, 1.48749),
        (-2.1761, d10, None),  # 10
        (INF, 0.0, None),
        (2.4496, 0.4386, 1.48749),
        (-3.239, 0.2807, 1.74077),
        (INF, d14, None),
        (4.5474, 0.2807, 1.816),  # 15
        (1.5642, 0.1986, None),
        (2.139, 1.2632, 1.51742),
        (-1.4887, 0.2807, 1.95906),
        (-1.9433, 0.7334, None),
        (INF, 5.2193, 1.63854),  # 20
        (INF, 0.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11751754B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
print(json.dumps(out))
