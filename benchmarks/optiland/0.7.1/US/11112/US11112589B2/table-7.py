"""Miniature camera lens, 4 elements, 2.81 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.7124, -0.006654, -0.018292, 0.39677, -3.1421, 8.5995, -11.053, 5.2538),
    2: (54.0698, -0.0041259, -1.4651, 11.714, -54.758, 139.97, -185.91, 100.02),
    4: (98.4162, -0.22706, -0.058956, -2.7092, 14.086, -35.542, 43.923, -19.934),
    5: (97.6404, -0.079, -0.15715, -1.5687, 7.0711, -14.368, 14.449, -5.5058),
    6: (-0.6907, 0.68075, -1.5533, 2.2973, -2.253, 1.4744, -0.12067, -0.2831),
    7: (-2.4655, -0.16318, -0.15158, 0.69222, -1.6343, 2.1927, -1.361, 0.30994),
    8: (-0.6677, -0.25669, 0.17332, -0.085329, 0.02791, -0.0059548, 0.00074489, -4.1371e-05),
    9: (-6.9793, -0.05467, 0.025672, -0.0077073, 0.0019548, -0.00050207, 8.0995e-05, -5.3194e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6458, 0.4128, 1.53),  # 1
    (7.3009, 0.0314, None),
    (INF, 0.515, None),
    (-8.0511, 0.2683, 1.53),
    (-11.8326, 0.3694, None),  # 5
    (-0.7883, 0.4249, 1.62),
    (-0.8132, 0.035, None),
    (1.4629, 0.8, 1.62),
    (1.1992, 0.4439, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.6621, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112589B2/table-7")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
