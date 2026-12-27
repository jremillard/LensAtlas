"""US12809140B2/example-24: zoom lens, 19 elements, 48.81 to 128.7 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d5, d12, d17, d20
    1: (48.81, 2.88, 1.5587, 9.227, 5.1655, 34.1899),
    2: (87.33, 2.88, 24.3841, 9.2839, 4.1803, 12.2928),
    3: (128.7, 2.88, 36.1925, 2.9711, 6.9939, 3.9836),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, -5.4924868e-20, -1.5460946e-05, 4.1276173e-06, -1.4338099e-06, 2.0852612e-07, 4.0245045e-09, -4.9397721e-09, 3.1660018e-10, 5.0187446e-11, -5.4242798e-12, -2.916296e-13, 4.296947e-14, 1.1653347e-15, -1.9787383e-16, -3.8121062e-18, 5.5937279e-19, 7.2969857e-21, -8.0564584e-22),
    23: (0.0, -6.2771277e-20, 5.9553144e-06, -5.149389e-06, 1.3760352e-06, -1.6516885e-09, -5.1465689e-08, 4.5164189e-09, 8.288905e-10, -1.2186549e-10, -5.4274069e-12, 1.4373493e-12, -1.3811067e-15, -8.7246371e-15, 1.9991107e-16, 2.6566232e-17, -9.4079556e-19, -3.2034689e-20, 1.379871e-21),
    29: (0.0, 1.2337303e-20, -2.6184926e-06, 2.8950359e-07, -2.1633773e-07, 1.3678614e-08, 8.7556193e-09, -1.1968484e-09, -1.3417587e-10, 2.6708691e-11, 9.0940049e-13, -3.0159255e-13, -5.0384884e-16, 1.9054206e-15, -3.2233946e-17, -6.4198909e-18, 1.8851394e-19, 8.9766807e-21, -3.4460688e-22),
    30: (0.0, 0.0, 4.0498615e-06, 1.8034123e-06, -4.2641219e-07, -6.7401578e-09, 1.7713414e-08, -1.4634298e-09, -3.1728446e-10, 4.3797246e-11, 2.578639e-12, -5.6727772e-13, -4.909147e-15, 3.8103531e-15, -6.0615091e-17, -1.2982283e-17, 3.9395696e-19, 1.7769638e-20, -7.0740619e-22),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (73.2013, 1.946, (1.91082, 35.25)),  # 1
        (56.7115, 7.7773, (1.437, 95.1)),
        (7847.0026, 0.2615, None),
        (75.1784, 4.9969, (1.437, 95.1)),
        (534.2565, d5, None),  # 5
        (141.7379, 3.6283, (1.437, 95.1)),
        (-161.8123, 2.923, None),
        (1120.0, 1.0503, (1.59282, 68.62)),
        (30.1161, 3.0, (1.95906, 17.47)),
        (32.15, 3.9395, None),  # 10
        (-43.5816, 0.7479, (1.7725, 49.6)),
        (82.851, d12, None),
        (502.0206, 2.8053, (1.816, 46.62)),
        (-60.9855, 0.1, None),
        (49.953, 0.9534, (1.95906, 17.47)),  # 15
        (21.095, 4.0821, (1.834, 37.16)),
        (46.4032, d17, None),
        (-53.5867, 0.8861, (1.552, 70.7)),
        (41.3107, 2.8829, (1.95906, 17.47)),
        (453.4546, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (20.1445, 6.3498, (1.4971, 81.56)),
        (-917.2125, 0.0998, None),
        (45.3372, 3.0, (1.95906, 17.47)),
        (60.7784, 0.1, None),  # 25
        (42.0542, 0.844, (1.738, 32.33)),
        (14.3228, 3.1982, (1.497, 81.61)),
        (20.6819, 23.7737, None),
        (23.7331, 3.9601, (1.497, 81.61)),
        (79.3455, 0.3, None),  # 30
        (46.6656, 3.5, (1.6968, 55.53)),
        (-2392.7266, 0.1, None),
        (54.9642, 0.8, (1.72047, 34.71)),
        (21.8402, 38.5126, None),
        (INF, 2.85, (1.51633, 64.14)),  # 35
        (INF, 1.0061, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-24")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 34, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[33:-1])
    )
print(json.dumps(out))
