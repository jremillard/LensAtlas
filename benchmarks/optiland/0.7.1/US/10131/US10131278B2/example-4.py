"""Miniature camera lens, 6 elements, 5.26 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-60.192, 0.000715, -0.000299484, -0.000192989, 7.03614e-05, -7.45152e-06, 0.0),
    4: (-2.266, -0.00396894, 0.000586683, -4.34962e-05, -4.63892e-06, 0.0, 0.0),
    8: (0.0, -0.00107589, -0.000194981, 8.71216e-06, -7.65643e-07, 0.0, 0.0),
    9: (0.0, -0.00410167, 0.00169132, -0.000378877, 3.75628e-05, -9.77655e-07, -3.28136e-08),
    10: (0.0, -0.000162526, 0.00349337, -0.00103857, 0.000119072, -4.6831e-06, 0.0),
    11: (-0.2854, -0.00140092, 0.00450184, -0.000954987, 6.69026e-05, 0.0, 0.0),
    12: (-4.806, 0.000891, 7.70123e-05, 2.04118e-05, -2.16515e-06, 0.0, 0.0),
    13: (0.0, -0.00937808, 0.000259187, 1.14542e-05, 2.5892e-06, -7.55825e-07, 3.20686e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.142, 0.75, 1.48749),  # 1
    (3.23, 0.91, None),
    (10.703, 1.53, 1.6379),
    (6.773, 0.25, None),
    (INF, 0.38, None),  # 5
    (64.169, 4.0, 1.83481),
    (-6.345, 0.27, None),
    (4.322, 2.3, 1.535),
    (-7.47, 0.1, None),
    (-10.633, 0.75, 1.6379),  # 10
    (4.076, 1.52, None),
    (3.544, 2.24, 1.535),
    (5.587, 0.42, None),
    (INF, 0.5, 1.5168),
    (INF, 1.074585, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10131278B2/example-4")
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
