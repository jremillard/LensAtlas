"""Zoom lens, 10 elements, 4.63 to 44.11 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d12, d16, d18
    1: (1.0, 19.1, 5.7, 7.25, 1.004795),
    2: (11.0, 9.1, 3.0, 9.95, 0.9960178),
    3: (16.8, 3.3, 5.34, 7.61, 0.9973703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0096288, 1.343e-06, -9.56e-09, 1.0825e-11, 0.0),
    8: (-1.1619, 7.5069e-06, -4.0615e-06, 1.898e-07, -2.3593e-08),
    10: (0.002835, -0.00012969, -4.1537e-06, -3.1595e-07, 1.3782e-08),
    11: (-2.796, 5.5789e-05, 2.3456e-07, -6.8684e-08, 1.1339e-09),
    13: (-0.16836, -0.00011359, -1.2646e-06, 7.3131e-08, -8.8392e-10),
    16: (-0.20647, 0.00015689, -1.1925e-06, 5.4109e-08, -7.8601e-10),
}  # fmt: skip


def rows(d5, d10, d12, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (46.2, 1.2, 1.583),  # 1
        (15.243, 7.5, 1.5254),
        (-68.53, 0.2, None),
        (16.191, 3.0, 1.48749),
        (41.272, d5, None),  # 5
        (-82.963, 0.55, 1.72916),
        (5.157, 2.45, None),
        (-10.238, 1.2, 1.5254),
        (7.258, 2.4, 1.583),
        (-34.737, d10, None),  # 10
        (16.256, 2.8, 1.492),
        (-50.0, d12, None),
        (16.387, 4.3, 1.5254),
        (-10.107, 1.3, 1.583),
        (11.047, 4.6, 1.5254),  # 15
        (-11.397, d16, None),
        (INF, 4.9, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5546231A/example-4")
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
