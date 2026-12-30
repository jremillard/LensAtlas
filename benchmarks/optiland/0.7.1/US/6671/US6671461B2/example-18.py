"""Zoom viewfinder with a picture inside, 7 elements, 0.435 to 1.691 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (11.1798, 1.7379, 7.6797),
    2: (6.8982, 8.5495, 5.1496),
    3: (3.2011, 16.3243, 1.0719),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3005, 6.14835e-05, -1.68311e-06, 8.77195e-09),
    3: (-0.2546, -2.04009e-06, -1.97626e-06, 8.97003e-09),
    4: (-0.0188, 0.000156534, -1.56324e-06, 1.26722e-08),
    5: (0.2126, 0.000466912, -3.8624e-05, 1.14314e-06),
    6: (-0.0436, -0.000220422, -2.72889e-05, 8.4383e-07),
    8: (0.1534, 0.000224324, -3.90532e-06, 2.12435e-08),
    9: (0.0178, 4.5062e-05, -3.09867e-06, 0.0),
    12: (0.0, -0.000756343, 8.42941e-07, 0.0),
    15: (0.0, 3.82666e-05, 2.37037e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (99.5495, 1.0, 1.58423),  # 1
        (10.1706, d2, None),
        (10.3729, 4.4126, 1.52542),
        (-19.6559, d4, None),
        (-9.5997, 1.0, 1.58425),  # 5
        (9.8997, d6, None),
        (14.3933, 9.9, 1.52542),
        (-15.6309, 0.5, None),
        (15.7116, 22.494, 1.52542),
        (INF, 2.316, None),  # 10
        (INF, 3.6826, None),
        (27.7932, 16.0681, 1.52542),
        (-173.7673, 2.3552, None),
        (35.5235, 4.0389, 1.52542),
        (-14.3073, 22.5403, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-18")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
