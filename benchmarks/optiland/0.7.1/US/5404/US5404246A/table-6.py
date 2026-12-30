"""Projection television lens, 9 lenses, f = 224.84 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.759106, -9.37794e-09, 2.42698e-12, 4.1435e-16, -3.24464e-20),
    4: (-3.3191, 2.11392e-08, 2.81408e-12, 5.8679e-16, -4.26418e-20),
    15: (-5.0, -3.25251e-07, -1.94707e-11, 1.50776e-16, -1.07923e-19),
    16: (-5.0, -2.78553e-07, -2.63582e-11, 1.68622e-15, -1.19529e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (180.39177, 32.802875, 1.59149),  # 1
    (752.21962, 2.205591, None),
    (332.29388, 12.0, 1.49413),
    (550.0062, 23.699219, None),
    (-1835.35903, 7.36588, 1.62421),  # 5
    (163.29793, 39.763999, None),
    (235.23342, 30.699717, 1.59149),
    (-9968.80675, 5.0, None),
    (295.3916, 35.0, 1.59149),
    (-398.57115, 5.103304, None),  # 10
    (-524.56807, 7.36588, 1.62421),
    (358.70769, 6.160862, None),
    (368.86416, 35.0, 1.59149),
    (-344.14859, 82.092444, None),
    (-619.28043, 12.0, 1.49413),  # 15
    (-621.10919, 35.56828, None),
    (-123.63279, 6.388897, 1.62421),
    (INF, 15.0, 1.40186),
    (INF, 11.0, 1.53968),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5404246A/table-6")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
