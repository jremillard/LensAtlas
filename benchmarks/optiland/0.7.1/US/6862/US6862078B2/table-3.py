"""Lithography lens for 193 nm, NA 0.8, four aspheric surfaces. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 68.91  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.77826e-08, 1.834493e-12, -8.61369e-17, -3.10456e-21),
    6: (0.0, -1.19582e-07, 5.72777e-13, 2.53461e-17, -1.74207e-21),
    26: (0.0, 1.01023e-07, -1.16323e-11, -5.88509e-16, 2.98472e-20),
    47: (0.0, 4.35107e-08, -2.37192e-12, -2.46845e-16, 1.56567e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.52, 1.5603261),  # 1
    (396.77, 3.0, None),
    (254.008, 24.42, 1.5014548),
    (-934.473, 3.0, None),
    (-12906.162, 12.0, 1.5603261),  # 5
    (155.27, 48.71, None),
    (-138.969, 19.68, 1.5603261),
    (-365.69, 12.17, None),
    (-721.284, 42.56, 1.5014548),
    (-372.35, 14.41, None),  # 10
    (8373.957, 52.39, 1.5014548),
    (-354.413, 8.35, None),
    (1031.713, 49.83, 1.5603261),
    (-549.575, 21.26, None),
    (249.361, 64.78, 1.5014548),  # 15
    (1823.143, 3.0, None),
    (291.668, 38.62, 1.5014548),
    (811.496, 3.72, None),
    (211.542, 26.55, 1.5014548),
    (282.982, 3.52, None),  # 20
    (150.387, 23.88, 1.5603261),
    (168.182, 36.14, None),
    (-3641.124, 12.0, 1.5603261),
    (125.009, 38.28, None),
    (-156.902, 14.19, 1.5603261),  # 25
    (123.218, 43.61, None),
    (-116.259, 12.95, 1.5603261),
    (1233.016, 10.6, None),
    (-813.248, 37.67, 1.5014548),
    (-193.265, 3.0, None),  # 30
    (-368.334, 26.36, 1.5603261),
    (-224.645, 3.01, None),
    (1410.985, 63.02, 1.5603261),
    (-218.896, 4.24, None),
    (INF, 4.18, None),  # 35
    (326.13, 46.86, 1.5014548),
    (-1078.234, 17.43, None),
    (-378.423, 57.18, 1.5603261),
    (1092.919, 84.29, None),
    (265.072, 64.79, 1.5014548),  # 40
    (-1076.165, 3.15, None),
    (175.673, 39.4, 1.5603261),
    (389.87, 3.07, None),
    (132.696, 44.0, 1.5603261),
    (558.221, 12.33, None),  # 45
    (-1378.349, 12.26, 1.5603261),
    (409.951, 6.01, None),
    (96.901, 24.21, 1.5014548),
    (164.26, 11.54, None),
    (333.758, 18.07, 1.5014548),  # 50
    (2155.618, 12.21, None),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6862078B2/table-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
