"""Zoom lens, 14 elements, 6.05251 to 29.95844 mm, f/3.9438 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d9, d14, d17, d22, d24
    1: (0.59715, 8.86423, 7.17325, 3.54306, 5.38194),
    2: (5.39994, 4.06909, 4.71443, 4.86863, 6.51275),
    3: (8.16582, 1.29558, 0.69992, 13.89888, 1.49945),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3194, 5.2239e-05, -3.8234e-06, 6.466e-08),
    6: (0.1028, -9.5972e-05, 1.0792e-05, -2.9962e-07),
    7: (-0.0611, 1.4691e-07, -8.1251e-07, -1.2322e-08),
    12: (-0.3278, 0.00097162, -0.00012498, 5.4205e-06),
    13: (-1.0249, 0.0004011, -1.7438e-06, 0.0),
    14: (2.51, 0.00070971, -8.9379e-05, 4.293e-06),
    18: (-0.5992, 3.9914e-05, 2.4558e-05, -1.1059e-06),
    19: (-0.7493, 0.00021838, 2.7442e-05, -1.3651e-06),
    23: (-0.6951, -1.8452e-05, 1.1428e-05, -3.9082e-07),
}  # fmt: skip


def rows(d9, d14, d17, d22, d24):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (26.5979, 1.0, 2.14352),  # 1
        (10.3157, 2.0, None),
        (INF, 9.8, 2.14352),
        (INF, 0.2, None),
        (40.8381, 0.1, 1.63494),  # 5
        (23.7933, 2.4, 1.8061),
        (-30.1715, 0.15, None),
        (19.113, 1.8, 1.8061),
        (-119.8394, d9, None),
        (-34.9794, 0.5, 1.816),  # 10
        (10.9296, 0.9, None),
        (-14.693, 0.6, 1.6935),
        (8.7042, 0.5, 1.73),
        (37.7922, d14, None),
        (INF, 0.7, None),  # 15
        (22.5727, 1.0, 1.58913),
        (-41.7124, d17, None),
        (9.5707, 2.5, 1.83481),
        (-37.83, 0.15, None),
        (16.6509, 1.6, 1.6968),  # 20
        (-18.929, 0.5, 2.00069),
        (8.3709, d22, None),
        (12.6634, 1.6, 1.5254),
        (-58.3642, d24, None),
        (-7.6262, 0.6, 2.14352),  # 25
        (-15.2919, 2.0, 1.51633),
        (-7.0092, 0.6, None),
        (INF, 0.8, 1.51633),
        (INF, 0.8, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8446678B2/example-5")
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
