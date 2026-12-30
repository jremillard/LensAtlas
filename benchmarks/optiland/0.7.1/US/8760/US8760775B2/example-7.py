"""Miniature camera lens, 5 elements, 3.71 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.29131, -0.2010249, 2.85939, -5.209293, -10.70515, 64.36911, -68.38757, -121.9076, 198.9858, 267.1915, -390.015, -530.7924, 740.1124, 220.5278, -386.3431),
    2: (-74.38978, -0.07596662, 0.4761456, -1.729397, -2.111219, 20.83717, -18.31907, -91.54671, 187.3749, 8.407868, -179.4204, -161.2204, 403.2003, -99.36349, -72.96335),
    3: (-92.40735, 0.2191405, -1.852364, 3.504125, 4.65582, -23.50062, 10.70769, 53.81063, -50.98569, -54.15085, 36.36535, 94.34085, -54.45885, -56.08746, 37.06316),
    4: (12.37596, 0.03213975, -0.4236793, 0.4695608, 0.6365888, 5.679785, -17.10888, 5.08379, 25.6506, -23.96102, 26.12783, -52.26694, 16.00591, 40.20208, -26.93246),
    5: (-100.99939, -0.07984034, 0.3900477, -4.525381, 14.19722, -15.73323, -26.36404, 142.7098, -294.0955, 340.7008, -172.6002, -102.2431, 264.983, -216.3759, 69.3174),
    6: (-100.82479, 0.06157097, -0.6837481, 0.6529516, -0.1676528, 1.338091, -5.326656, 3.971905, 4.77288, 2.772194, -30.74511, 41.0804, -24.8317, 9.791526, -2.658077),
    7: (-74.86077, -0.140354, -0.02364643, -2.46623, 5.179346, -1.956451, -1.809132, -15.41947, 33.51944, -10.08848, -17.49397, -3.995847, 26.14531, -14.2851, 1.834485),
    8: (-15.3041, -0.1638214, -0.767403, 0.6806176, 1.149963, -2.775941, 0.8933919, 2.314921, -2.031597, -0.3434673, 0.8424523, -0.1300711, -0.01118615, -0.07148824, 0.02741689),
    9: (-16.57102, 0.3923576, -0.7973467, -1.338065, 1.973285, 0.3614574, -1.101139, 0.09046331, 0.02782098, 0.3364308, -0.2248139, -0.004653631, 0.04633575, -0.01569757, 0.001697959),
    10: (-4.456033, 0.2704724, -1.351114, 0.8324029, 0.5669763, -0.6082867, -0.08591273, 0.2157871, -0.04138777, 0.0006788752, -0.01897614, 0.01193255, -0.00194464, -0.000184653, 5.772388e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1599, 0.4253, 1.533914),  # 1
    (11.5573, 0.1145, None),
    (-2.8925, 0.35, 1.633506),
    (-14.9979, 0.1048, None),
    (3.4794, 0.3998, 1.533914),  # 5
    (6.8365, 0.6012, None),
    (19.6111, 0.4999, 1.633506),
    (1.33, 0.2105, None),
    (0.9515, 0.3998, 1.533914),
    (1.2375, 0.4, None),  # 10
    (INF, 0.1, 1.51633),
    (INF, 0.276518, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8760775B2/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
