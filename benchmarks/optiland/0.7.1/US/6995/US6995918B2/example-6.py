"""Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 2.099767e-08, 9.783077e-13, -1.844192e-16, 3.604034e-20, -4.028724e-24, 1.81382e-28),
    3: (5.0, 5.501181e-07, 1.471305e-10, 2.886973e-14, -5.770432e-17, 2.143537e-20, -3.24009e-24),
    4: (-4.0, -9.10811e-09, -4.29951e-13, -1.602876e-17, 3.30971e-21, -7.11589e-25, 4.509207e-29),
    5: (0.0, -2.136611e-08, 4.694331e-13, 1.022387e-17, -1.167939e-21, 3.965841e-26, -6.232492e-31),
    8: (0.0, -9.037445e-09, 3.670281e-13, 2.497754e-17, -1.935627e-21, 9.346277e-26, -2.137993e-30),
    10: (0.0, 1.834298e-07, -9.750539e-12, -4.421365e-15, -1.558851e-18, -7.137854e-23, -1.911788e-26),
    12: (0.0, 9.777784e-08, -1.87338e-12, -2.797369e-15, 9.646417e-19, -2.470578e-22, 3.056952e-26),
    15: (0.0, 8.427543e-11, 1.174046e-11, 5.170272e-16, -9.544492e-20, 3.689421e-23, -4.096568e-27),
    16: (0.0, 3.081549e-08, -1.715163e-11, -1.340386e-15, 4.768602e-19, -4.768922e-23, 1.934145e-27),
    18: (0.0, -2.081579e-07, -2.247876e-11, 7.527512e-15, 2.070479e-18, -5.194783e-22, 1.217812e-25),
    21: (0.0, 2.662651e-07, -3.356811e-10, -5.994494e-14, 9.695043e-17, -1.088463e-19, 3.144081e-23),
    22: (0.0, 3.826198e-07, -2.597161e-10, -5.670062e-14, 7.056558e-17, -9.170412e-20, 2.592177e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (182.669, 30.734, 1.56),  # 1
    (-503.082, 207.487, None),
    (-210.424, -187.803, "mirror"),
    (659.854, 198.194, "mirror"),
    (444.311, 36.819, 1.56),  # 5
    (-268.965, 10.0, None),
    (453.477, 20.965, 1.56),
    (-50557.268, 242.048, None),
    (40075.824, 10.0, 1.56),
    (139.483, 106.449, None),  # 10
    (-315.12, 10.0, 1.56),
    (-568.73, 9.619, None),
    (INF, 12.608, None),
    (594.545, 31.653, 1.56),
    (-138.456, 36.327, None),  # 15
    (237.603, 34.661, 1.56),
    (-150.971, 0.1, None),
    (86.895, 17.884, 1.56),
    (114.792, 5.157, None),
    (161.292, 10.0, 1.56),  # 20
    (48.459, 2.549, None),
    (50.928, 29.428, 1.56),
    (-7294.344, 31.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-6")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
