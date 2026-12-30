"""Compact plastic camera lens, f = 10.02 mm, F/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.022092, 0.004971, -0.002012, 0.000759),
    2: (0.0, 0.016915, 0.001905, -0.000566, 0.000228),
    4: (0.0, -0.000542, -0.001445, -1.7676e-05, -2.1005e-05),
    5: (0.0, 0.000532, -0.000913, 9.7818e-05, -2.6015e-05),
    6: (0.0, 0.02975, -0.001536, 0.000357, -1.7813e-05),
    7: (0.0, 0.015015, -0.000516, 0.000157, -1.7916e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.871869, 0.882563, 1.492067),  # 1
    (-2.078649, 0.077102, None),
    (INF, 1.362577, None),
    (4.385774, 2.038735, 1.492067),
    (-4.896073, 0.2185, None),  # 5
    (-2.583927, 1.75298, 1.590088),
    (-7.200777, 5.0, None),
    (INF, 0.873, 1.518721),
    (INF, 3.121103, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414802B1/table-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
