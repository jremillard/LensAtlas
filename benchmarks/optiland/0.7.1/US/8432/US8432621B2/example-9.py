"""Zoom lens, 15 elements, 14.492 to 147.155 mm, f/4.081 to 5.772. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d12, d15, d16, d27
    1: (0.6, 3.037, 12.115, 8.5943, 13.897),
    2: (22.224, 2.538, 7.852, 1.2583, 32.832),
    3: (44.058, 6.54, 1.143, 0.7993, 44.981),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (3425.93, 2.18362e-05, -9.80298e-08, 3.60665e-10, 0.0),
    8: (-0.517, 3.70362e-05, 1.8391e-07, 7.64526e-10, 0.0),
    13: (0.0, 5.65472e-07, 0.0, 0.0, 0.0),
    17: (-7.988, 7.93184e-07, -1.85356e-06, 5.92816e-09, -4.61679e-11),
    18: (1411.903, -7.04577e-05, -2.03179e-06, 2.0823e-08, -1.45959e-10),
    22: (0.124, -1.31349e-05, -2.77725e-07, 2.08564e-08, -8.59325e-11),
    23: (-0.769, 7.81838e-05, 3.16953e-07, 2.67421e-09, 1.20019e-10),
}  # fmt: skip


def rows(d6, d12, d15, d16, d27):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (73.9302, 2.1, 1.8),  # 1
        (40.9035, 0.3, None),
        (40.4114, 7.151, 1.497),
        (495.9819, 0.15, None),
        (50.1867, 4.8618, 1.618),  # 5
        (262.522, d6, None),
        (-698.1634, 1.2, 1.8061),
        (12.264, 5.49, None),
        (-45.3052, 0.9, 1.8061),
        (62.3258, 0.15, None),  # 10
        (22.5487, 3.8729, 1.80518),
        (-32.3052, d12, None),
        (-16.5286, 0.5943, 1.63387),
        (-13.3269, 0.5808, 1.6968),
        (-932.4168, d15, None),  # 15
        (INF, d16, None),
        (24.941, 2.4958, 1.58913),
        (-365.2368, 0.15, None),
        (30.9852, 3.4724, 1.618),
        (-21.9888, 0.9, 1.90366),  # 20
        (433.4589, 2.5363, None),
        (24.3808, 8.3921, 1.497),
        (-25.6069, 5.38, None),
        (-31.637, 3.9973, 1.53172),
        (-14.8445, 1.2, 1.883),  # 25
        (-130.7616, 2.8597, 1.69895),
        (-72.2106, d27, None),
        (INF, 4.0, 1.51633),
        (INF, 0.745, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8432621B2/example-9")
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
out["ih_2"] = None  # this program cannot calculate it
out["ih_3"] = None  # this program cannot calculate it
print(json.dumps(out))
