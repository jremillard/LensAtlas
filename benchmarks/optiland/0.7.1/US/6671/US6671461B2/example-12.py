"""Zoom viewfinder with a picture inside, 7 elements, 0.53 to 2.05 times. Optiland 0.7.1.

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
    1: (11.4582, 1.2808, 8.0121),
    2: (6.8773, 8.5674, 5.3064),
    3: (3.0038, 16.7674, 0.9799),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2951, 2.66909e-05, -2.25605e-07, 9.99104e-11),
    3: (-0.2614, -8.86459e-05, -2.02523e-07, -5.25729e-09),
    4: (-0.0224, 6.51575e-05, -1.53327e-07, -1.18392e-09),
    5: (0.2138, 0.000433241, -1.93785e-05, 4.02985e-07),
    6: (-0.0427, -9.91769e-05, -1.51811e-05, 3.40669e-07),
    8: (0.1565, 0.000228575, -1.22359e-07, 3.27751e-08),
    9: (0.014, 4.56644e-06, -9.81069e-07, 0.0),
    12: (0.0, -0.000724335, 3.64409e-06, 0.0),
    15: (0.0, 4.99493e-05, 9.74998e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (52.6894, 1.0, 1.58423),  # 1
        (9.9227, d2, None),
        (10.2741, 4.2589, 1.52542),
        (-23.8681, d4, None),
        (-10.348, 1.0, 1.58425),  # 5
        (10.648, d6, None),
        (11.1372, 9.9, 1.52542),
        (-26.1339, 0.5, None),
        (15.5869, 22.3572, 1.52542),
        (INF, 2.4528, None),  # 10
        (INF, 3.0665, None),
        (15.8132, 15.9408, 1.52542),
        (-75.757, 2.0915, None),
        (27.2996, 4.8098, 1.52542),
        (-16.0615, 16.822, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-12")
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
