"""Zoom lens, 17 elements, 29.22 to 350.06 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d13, d22, d25, d27, d30
    1: (2.64, 117.77, 40.76, 4.1, 39.35, 8.85, 22.41013),
    2: (98.22, 22.2, 11.52, 27.29, 52.78, 1.46, 22.461681),
    3: (115.75, 4.67, 5.51, 35.34, 45.61, 6.59, 22.463263),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.513265, 8.70559e-07, 2.82689e-10, 5.01107e-13),
    14: (-0.685397, -2.98975e-09, -1.62801e-10, 3.65985e-14),
    18: (0.755655, -2.59343e-06, -3.341e-10, -5.60596e-13),
    23: (134.806, 4.9662e-07, -3.04205e-10, 3.60323e-13),
    27: (6.80445, -3.77298e-07, -2.6916e-10, 8.55024e-14),
}  # fmt: skip


def rows(d5, d12, d13, d22, d25, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (305.835, 4.38, 1.9165),  # 1
        (136.484, 21.6, 1.59522),
        (-5171.068, 0.46, None),
        (134.374, 15.89, 1.59522),
        (1128.496, d5, None),  # 5
        (145.464, 2.92, 1.85135),
        (46.127, 14.44, None),
        (-88.153, 2.19, 1.59522),
        (58.535, 7.87, 1.95906),
        (173.425, 7.76, None),  # 10
        (-54.885, 2.04, 1.6968),
        (-111.212, d12, None),
        (INF, d13, None),
        (54.374, 13.7, 1.59349),
        (-272.852, 14.78, None),  # 15
        (271.591, 2.92, 1.738),
        (48.383, 3.21, None),
        (48.139, 11.1, 1.59349),
        (-221.253, 2.1, None),
        (98.862, 10.46, 1.497),  # 20
        (-49.268, 2.75, 1.65412),
        (-106.474, d22, None),
        (-818.992, 6.42, 1.95906),
        (-87.882, 2.04, 1.883),
        (37.127, d25, None),  # 25
        (131.936, 8.84, 1.59522),
        (-257.265, d27, None),
        (111.434, 10.75, 1.59522),
        (-103.993, 2.17, 1.85478),
        (-177.79, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10761302B2/embodiment-5")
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
