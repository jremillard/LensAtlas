"""Zoom lens, 8 elements, 39.322 to 151.378 mm, f/4.58 to 12.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (1.866, 10.544, 7.234449),
    2: (6.43, 4.842, 26.916231),
    3: (10.05, 0.86, 66.020312),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00012163, -3.817e-06, 4.6157e-07, -1.4655e-08),
    14: (0.0, -3.3546e-06, 2.1515e-07, -2.4505e-12, -8.0695e-11),
    16: (0.0, 8.2952e-05, 7.6254e-07, -1.6051e-08, 2.3594e-10),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (11.733, 3.35, 1.497),  # 1
        (-33.28, 0.1, None),
        (-35.98, 1.15, 1.7725),
        (59.514, d4, None),
        (-34.69, 1.0, 1.8061),  # 5
        (32.528, 0.1, None),
        (30.064, 1.5, 1.68893),
        (-83.165, 1.0, None),
        (INF, 2.395, None),
        (128.061, 2.09, 1.497),  # 10
        (-13.458, d11, None),
        (-13.622, 1.0, 1.7725),
        (-38.242, 0.468, None),
        (-38.789, 2.788, 1.78472),
        (-17.141, 1.4, None),  # 15
        (-10.808, 1.1, 1.72916),
        (-52.968, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519095B1/example-3")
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
