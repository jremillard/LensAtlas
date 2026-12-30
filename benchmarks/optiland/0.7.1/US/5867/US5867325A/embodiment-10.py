"""Wide-angle zoom lens for a compact camera, 9 elements, 28.24 to 79.1423 mm, f/3.6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (17.4357, 5.8276, 14.8683),
    2: (8.573, 3.5838, 27.5533),
    3: (1.2558, 2.2306, 52.2012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.4851e-05, -4.133e-08, -8.8335e-11, -2.2768e-13),
    8: (0.0, -1.3973e-05, -4.6851e-08, 5.3572e-10, -5.2898e-12),
}  # fmt: skip


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-62.5972, 1.3814, 1.84042),  # 1
        (17.5587, 3.1782, None),
        (25.4141, 3.7674, 1.7552),
        (278.1139, d4, None),
        (17.2463, 4.7343, 1.48749),  # 5
        (-165.0839, 1.507, None),
        (INF, 1.8839, None),
        (18.2126, 5.6512, 1.56384),
        (-15.9258, 1.2558, 1.86074),
        (-84.1314, 0.8054, None),  # 10
        (INF, 2.097, None),
        (50.1432, 1.507, 1.69895),
        (-32.2233, 1.0047, 1.77279),
        (20.5654, d14, None),
        (-191.0295, 3.1395, 1.6727),  # 15
        (-20.9698, 2.8256, None),
        (-10.1338, 1.2558, 1.7481),
        (-25.1297, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5867325A/embodiment-10")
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
