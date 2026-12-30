"""Zoom lens, 5 elements, 4.2 to 15.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (12.428, 3.3613, 1.9525),
    2: (0.6815, 14.3095, 1.439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (1.891247, -0.000550292627, -3.90081893e-05, 2.22517662e-06, -3.29480912e-08, -8.88537388e-11, 1.18244619e-10, -5.75716349e-12),
    4: (1.371508, -0.000779519566, -3.17852908e-05, 2.57527394e-06, -1.09806363e-07, 6.05255361e-09, -1.85306142e-10, -6.48843465e-13),
    5: (-3.38292, 0.00761616608, -0.000501392006, -4.92792716e-05, 4.20706002e-05, -1.02950127e-05, 1.42880302e-06, -1.01939687e-07),
    6: (-147.4572, 0.000179622017, 0.000594625391, -0.000600809753, 0.000290545574, -7.2952915e-05, 9.23481619e-06, -4.81524134e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (114.4, 0.7, 1.7725),  # 1
        (5.52, 1.613, None),
        (10.86, 1.32, 1.8466),
        (22.199, d4, None),
        (3.54, 1.1417, 1.7433),  # 5
        (-29.0738, 0.066, None),
        (5.51, 0.989, 1.9228),
        (2.42, 0.558, None),
        (INF, d9, None),
        (23.815, 1.3667, 1.6967),  # 10
        (-14.8019, d11, None),
        (INF, 0.3, 1.5168),
        (INF, 0.3, None),
        (INF, 0.5, 1.5168),
        (INF, 0.4, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270096B2/example-1")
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
