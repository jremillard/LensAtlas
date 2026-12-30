"""Blu-ray type disc lens with corrector, 4 elements, NA 0.85, 410 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.41  # um
STOP = 5
EPD = 0.031  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-324.946662, 0.0447672, 0.00957027, 0.0113985, -0.00867886, 0.00180116, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -0.0049029, 0.00404106, 0.0253524, 0.0104942, 0.0072269, -4.36589e-11, -1.87935e-11, -8.24192e-12, 0.0),
    3: (0.0, -0.000149581, -3.48942e-05, 0.000323753, 5.65503e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.439915, 0.00111554, 0.000338402, 5.16269e-05, -4.97864e-06, 5.48935e-05, -1.19397e-05, 0.0, 0.0, 0.0),
    6: (-0.532727, 0.00378419, 0.00127353, 0.00159295, -0.00338359, 0.00244551, -0.000645421, -9.09806e-05, 4.2038e-05, -4.80973e-08),
    8: (0.0, 0.26739, -0.565493, 0.561032, -0.230571, 0.0154731, 1.19854e-15, 2.10943e-15, 6.62246e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.97723, 1.0, 1.7272),  # 1
    (4.10804, 5.498, None),
    (-8.28963, 1.5, 1.60449),
    (-3.98941, 5.0, None),
    (INF, 0.0, None),  # 5
    (1.44232, 1.143, 1.76781),
    (INF, 1.199, 1.80304),
    (-6.92233, 0.47, None),
    (INF, 0.1, 1.62),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7038995B2/table-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["objective"] = focal_length(build(ROWS[5:8], first=6))
print(json.dumps(out))
