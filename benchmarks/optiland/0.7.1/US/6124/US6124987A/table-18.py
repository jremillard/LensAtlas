"""Zoom lens, 6 elements, 6.70613 to 18.6782 mm, f/2.9 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (17.17793, 3.94863, 1.50038, 1.012431),
    2: (6.31519, 3.94863, 5.94543, 1.005285),
    3: (1.49475, 3.94863, 11.43942, 0.988298),
    4: (17.17793, 3.79391, 1.65449, 1.012897),
    5: (6.31519, 3.6052, 6.28835, 1.006553),
    6: (1.49475, 3.23652, 12.15153, 0.988481),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.017592, 0.000412829, -1.39883e-05, 2.65921e-07, -1.81305e-09),
    3: (-0.472999, -0.000828729, 6.27939e-06, 1.2425e-07, -1.50934e-08),
    4: (-0.046049, -0.000857675, 5.18895e-06, -2.58998e-07, -2.7612e-09),
    5: (-0.074618, -6.06079e-05, 6.31403e-07, 7.76812e-07, -7.57451e-08),
    6: (-6.1e-08, -0.000156773, 7.18881e-07, 1.93463e-06, -1.83474e-07),
    8: (0.095177, -0.000956957, -4.33607e-05, -3.43505e-06, -6.36908e-07),
    9: (-0.002725, -0.000176801, -2.08501e-06, -1.82401e-05, 5.35074e-07),
    12: (-0.031177, 0.000160253, 2.441e-05, -3.4563e-06, 1.69326e-07),
    13: (-2e-06, 0.000263175, 1.7026e-05, -2.39111e-06, 1.17168e-07),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (41.03035, 0.8, 1.8042),  # 1
        (6.17918, 2.328578, None),
        (13.34897, 2.034413, 1.84666),
        (26.66507, d4, None),
        (6.39363, 2.051355, 1.595841),  # 5
        (1731.37898, 0.200042, None),
        (INF, 2.298918, None),
        (6.80296, 1.61721, 1.716975),
        (40.82105, 0.327082, None),
        (-37.77417, 0.8, 1.84666),  # 10
        (5.4707, d11, None),
        (12.71762, 3.016403, 1.673289),
        (-207.35833, d13, None),
        (INF, 2.9, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6124987A/table-18")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:4], first=1))
out["f_g2"] = focal_length(build(table[4:13], first=5))
out["f_e6"] = focal_length(build(table[11:13], first=12))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
