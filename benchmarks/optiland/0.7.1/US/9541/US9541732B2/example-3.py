"""Miniature camera lens, 6 elements, 2.56 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.60543379, 0.022760251, 0.060509472, -0.16426336, 0.23793564, -0.340305, 0.0, 0.0),
    2: (13703.889, 0.057510184, -0.091024051, 0.15600458, -0.43526319, 0.27561444, 0.0, 0.0),
    4: (9347.1575, 0.11245394, 0.10408097, -0.18268186, 0.014629164, 0.1275018, 0.0, 0.0),
    5: (-1.73939771, 0.11277813, 0.30737916, 0.31982921, -1.9916112, 4.0378858, 0.0, 0.0),
    6: (109.53273, -0.12566577, -0.18828168, 0.53801258, -0.65896349, -1.4165638, 0.0, 0.0),
    7: (181.31842, -0.22009076, -0.2047814, 0.10330486, -0.67783293, -0.16136738, 0.0, 0.0),
    8: (6003.7105, -0.43126671, -0.35758377, 0.25857895, 0.092172966, -1.206669, 0.0, 0.0),
    9: (-1641.6626, -0.38336147, -0.14282321, 0.10236929, 0.14764498, -0.28883926, 0.0, 0.0),
    10: (-74791.179, -0.12979717, -0.25193445, 1.6243053, -5.436818, 9.0274339, -7.6693111, 2.0405483),
    11: (-5.2971678, -0.16761197, 0.016526311, 0.59668008, -0.59889704, -0.16292783, 0.36607872, -0.1077766),
    12: (-2.8605342, -0.57011116, 0.74616023, -0.71061198, 0.2649266, 0.059416033, 0.07124337, -0.083526686),
    13: (-13.464866, -0.29399831, 0.365496, -0.31765136, 0.1696208, -0.062173881, 0.014920982, -0.0016748761),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1688, 0.4439, 1.544),  # 1
    (-91.5376, 0.0602, None),
    (INF, 0.0176, None),
    (62.9138, 0.1699, 1.65),
    (2.3286, 0.1092, None),  # 5
    (6.9674, 0.4381, 1.544),
    (-9.9991, 0.0626, None),
    (-89.7489, 0.1702, 1.65),
    (-40.2345, 0.2289, None),
    (63.56, 0.4981, 1.544),  # 10
    (-0.9547, 0.1842, None),
    (-1.474, 0.226, 1.544),
    (1.2454, 0.25, None),
    (INF, 0.25, 1.517),
    (INF, 0.1518, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9541732B2/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
