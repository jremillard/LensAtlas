"""Camera lens, 8 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-13.3, 0.319, 0.0697, -0.11, -1.23, -0.573, 5.59, -4.36),
    4: (-24.2, -0.0284, 0.105, -0.00218, -0.296, -0.0945, 0.238, 0.1),
    5: (-15.1, 0.107, -0.392, 0.446, 0.0717, -0.854, 0.501, 0.274),
    8: (-10.94, 0.224, -0.443, 0.232, 0.28, -0.217, -0.488, 0.494),
    9: (-54.1, 0.0194, 0.0636, -0.0854, -0.0953, 0.0945, 0.195, -0.217),
    12: (1.0, -0.0768, 0.068, -0.0186, 0.0218, 0.0436, 0.0237, -0.0357),
    13: (5.86, -0.409, 0.0361, 0.0659, 0.0684, -0.0188, -0.00609, -0.00145),
    16: (-1.821, -0.448, 0.364, -0.0746, -0.0387, 0.00935, 0.00795, -0.0026),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.64, 0.2, 1.48),  # 1
    (INF, 0.25, 1.5231),
    (INF, 0.15, 1.48),
    (-2.06, 0.08, None),
    (-17.2, 0.03, 1.58),  # 5
    (INF, 0.25, 1.5231),
    (INF, 0.03, 1.58),
    (1.37, 0.31, None),
    (3.7, 0.09, 1.48),
    (INF, 0.79, 1.5231),  # 10
    (INF, 0.14, 1.48),
    (-3.57, 0.59, None),
    (4.92, 0.03, 1.48),
    (INF, 0.25, 1.5231),
    (INF, 0.39, 1.48),  # 15
    (1.23, 0.4, None),
    (INF, 0.3, 1.5163),
    (INF, 0.12, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7911714B2/table-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
out["f_g1"] = focal_length(build(ROWS[0:4], first=1))
out["f_g2"] = focal_length(build(ROWS[4:8], first=5))
out["f_g3"] = focal_length(build(ROWS[8:12], first=9))
out["f_g4"] = focal_length(build(ROWS[12:16], first=13))
print(json.dumps(out))
