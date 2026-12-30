"""Camera lens, 7 elements, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.000147, -4.62e-07, 2.66e-09),
    6: (0.0, -0.000245, -1.37e-06, -1.11e-08),
    14: (0.0, -3.08e-05, 7.85e-08, -2e-10),
    15: (0.0, 2.08e-05, 4.59e-08, 1.9e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.71, 7.318, 1.775),  # 1
    (55.137, 0.1, None),
    (20.0, 1.632, 1.519),
    (10.004, 2.135, None),
    (14.141, 3.145, 1.828),  # 5
    (7.772, 4.323, None),
    (INF, 3.753, None),
    (-12.737, 4.755, 1.807),
    (-15.557, 0.1, None),
    (34.976, 4.657, 1.807),  # 10
    (-20.093, 0.443, None),
    (-20.152, 1.2, 1.746),
    (23.212, 0.588, None),
    (22.585, 7.179, 1.696),
    (-17.515, 3.0, None),  # 15
    (INF, 0.4, 1.518),
    (INF, 3.0, None),
    (INF, 0.5, 1.518),
    (INF, 11.771, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11269160B2/table-5")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
