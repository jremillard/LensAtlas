"""Magnifier with relay for a head-worn display, 12.6997 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 8.5154e-06, -3.21e-07, 4.009e-10, 5.416e-12, -2.4404e-14, 3.2668e-17),
    6: (3.0, -1.2464e-06, 1.5319e-09, 4.6979e-13, -1.064e-15, 4.5548e-19, 1.8313e-23),
    8: (3.0, -1.2464e-06, 1.5319e-09, 4.6979e-13, -1.064e-15, 4.5548e-19, 1.8313e-23),
    10: (0.0, 2.0238e-06, 2.2361e-08, -1.0468e-10, 4.7241e-13, 2.0573e-17, 1.333e-19),
    14: (0.0, 2.0238e-06, 2.2361e-08, -1.0468e-10, 4.7241e-13, 2.0573e-17, 1.333e-19),
    19: (4.9135, 0.00062842, -2.2704e-06, -1.3346e-08, 7.3415e-11, 1.2138e-12, -7.1008e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 19.2, None),  # 1
    (-58.636, 10.0, 1.49354),
    (-20.9887, 24.0, None),
    (INF, 32.0, None),
    (675.5401, 11.0, 1.49354),  # 5
    (-82.5756, 0.192, None),
    (675.5401, 11.0, 1.49354),
    (-82.5756, 103.5256, None),
    (INF, 20.0, None),
    (44.6622, 8.0, 1.49354),  # 10
    (-31.0249, 0.95, None),
    (-24.3594, 2.0, 1.59495),
    (-54.8983, 0.2, None),
    (44.6622, 8.0, 1.49354),
    (-31.0249, 0.95, None),  # 15
    (-24.3594, 2.0, 1.59495),
    (-54.8983, 20.08791, None),
    (16.0, 7.0, 1.49354),
    (-31.188, 8.07489, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677797A/table-6")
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
