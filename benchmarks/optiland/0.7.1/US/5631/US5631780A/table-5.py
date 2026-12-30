"""Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d18
    1: (INF, 3.7539, 37.8953),
    2: (716.8762, 2.9035, 38.753),
    3: (174.8345, 0.516, 41.2381),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0556, -9.09e-06, -7.0915e-08, 2.2572e-10, -1.0047e-12),
    14: (2.5739, 2.396e-05, 4.4206e-08, -5.2696e-11, 1.3795e-13),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (52.4425, 2.0, 1.77279),  # 1
        (24.8438, 9.0, None),
        (58.3318, 4.0, 1.80384),
        (143.0601, d4, None),
        (45.9683, 1.7, 1.6935),  # 5
        (18.7862, 7.6382, None),
        (35.0831, 14.0, 1.5168),
        (24.1314, 9.2, 1.84042),
        (-86.9583, 0.1, None),
        (228.8726, 1.5, 1.4645),  # 10
        (45.2843, 11.25, None),
        (-17.9486, 1.5, 1.86074),
        (92.0102, 4.7, 1.79631),
        (-36.499, 0.1, None),
        (-341.2686, 6.0, 1.7481),  # 15
        (-28.5847, 0.05, None),
        (-68.7799, 5.0, 1.713),
        (-28.1497, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5631780A/table-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
