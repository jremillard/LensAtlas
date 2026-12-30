"""Miniature camera lens, 6 elements, 1.2717 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-100.0, 0.00032086, -0.00021265, 1.3713e-05, -3.0135e-07, 1.1e-08),
    4: (-2.2, 0.00029965, 0.00046121, 0.0001327, -1.3511e-06, 9.0775e-08),
    5: (60.0, -0.0001838, 8.174e-05, -0.00012984, -2.4201e-05, 6.3479e-06),
    6: (-4.5, 0.00020053, -0.00018735, -0.00025864, 1.8301e-05, -2.4694e-05),
    8: (11.47, 0.017823, 0.00075286, 0.0017404, -0.0035933, 0.0012147),
    9: (-0.8836, -0.043637, 0.014743, -0.016556, 0.0092488, -0.002104),
    10: (273.1383, 0.0018912, 0.0021199, 0.00039693, -0.00043401, -0.00010428),
    11: (-8.3262, 0.0017324, 0.00012799, -6.6879e-05, 1.1923e-05, -9.393e-07),
    12: (-3.9115, 0.0047151, -0.00011518, 0.0002573, -3.1727e-05, 9.1656e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.9422, 1.0824, 1.77),  # 1
    (4.3, 2.5, None),
    (11.7094, 1.0824, 1.51),
    (1.6321, 1.7589, None),
    (-17.9436, 2.8, 1.8),  # 5
    (-3.9704, 0.5412, None),
    (INF, 0.4059, None),
    (6.546, 2.2, 1.51),
    (-0.8515, 0.6765, 1.58),
    (-36.5828, 0.1353, None),  # 10
    (4.6922, 1.4864, 1.63),
    (-4.5496, 0.1353, None),
    (INF, 0.5, 1.52),
    (INF, 0.0348, None),
    (INF, 0.4, 1.52),  # 15
    (INF, 2.165767, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333856B2/table-1")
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
