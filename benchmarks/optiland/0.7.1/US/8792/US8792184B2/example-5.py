"""Miniature camera lens, 3 elements, 3.5 mm, f/2.84. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.21222, 0.025445, 0.051251, -0.059334, 0.16782, -0.054255, -0.059734, 0.0),
    4: (5.3302, 0.040186, -0.15845, 0.55845, 0.011682, -3.4101, 5.9938, 0.0),
    5: (-50.0, -0.13696, 0.10524, -0.28614, 0.079964, -0.82943, 2.2925, -1.9808),
    6: (50.0, -0.10949, 0.096865, -0.068514, -0.03722, -0.0013706, 0.09203, -0.051516),
    7: (-23.734, -0.17456, 0.040097, 0.0019614, 0.0025368, -0.00027152, -0.00053792, 9.3865e-05),
    8: (-5.3229, -0.10922, 0.025954, -0.011196, 0.0021171, 0.00015579, -0.00012433, 1.5264e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (INF, -0.23, None),
    (1.104, 0.78, 1.5691),
    (1.904, 0.53, None),
    (-97.431, 0.3, 1.8136),  # 5
    (-87.147, 0.53, None),
    (5.206, 0.73, 1.5831),
    (2.638, 0.18, None),
    (INF, 0.15, 1.5163),
    (INF, 0.1, None),  # 10
    (INF, 0.5, 1.4714),
    (INF, 0.09, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8792184B2/example-5")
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
