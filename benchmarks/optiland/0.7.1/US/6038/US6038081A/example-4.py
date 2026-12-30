"""Video camera zoom lens, 11 elements, 4.59 to 44.1 mm, f/1.66 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d19
    1: (0.55, 18.92, 8.32, 7.65, 2.004566),
    2: (11.36, 8.11, 3.83, 12.14, 2.001738),
    3: (17.75, 1.72, 3.62, 12.35, 1.95466),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (7.3669, 0.0, -1.25644e-06, -5.93197e-09, 1.37858e-10, 6.36718e-13, -1.88541e-15),
    3: (31.3193, 0.0, 7.69046e-06, -1.45473e-08, 1.57536e-10, 2.29179e-12, -1.14979e-14),
    8: (-1.0412, 0.0, 0.00014529, -1.1071e-05, -3.9745e-06, 3.9316e-07, -1.0772e-08),
    10: (0.23496, 0.0, 7.6273e-05, -4.463e-06, -3.1829e-07, 1.7436e-08, 0.0),
    11: (0.40194, 0.0, -0.00056266, 5.1625e-05, -2.5758e-06, 6.4442e-08, -6.4453e-10),
    12: (-0.27021, 6.4379e-06, -0.00051903, 5.4096e-05, -2.582e-06, 6.2429e-08, -6.1098e-10),
    13: (0.73705, 0.0, -0.00033959, 2.6882e-05, -1.6371e-06, 4.2405e-08, -4.3437e-10),
    15: (-4.5593, 0.0, 0.00051864, 1.4735e-05, -1.7476e-06, 6.1647e-08, -8.0236e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (111.985, 5.5, 1.5247),  # 1
        (-18.152, 1.5, 1.583),
        (-130.078, 0.2, None),
        (21.285, 3.7, 1.5247),
        (-138.844, d5, None),  # 5
        (59.909, 0.55, 1.7725),
        (4.992, 2.6, None),
        (-6.829, 1.0, 1.497),
        (6.442, 2.2, 1.583),
        (-27.611, d10, None),  # 10
        (15.495, 2.55, 1.497),
        (-36.512, d12, None),
        (17.312, 3.2, 1.497),
        (-13.39, 1.5, 1.583),
        (9.756, 0.35, None),  # 15
        (12.575, 4.1, 1.58913),
        (-12.575, d17, None),
        (INF, 4.48, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038081A/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
