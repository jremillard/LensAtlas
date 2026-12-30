"""Wide-angle projection lens with room for a mirror, 88.8 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-2.0328, 0.021299, 0.01951, -0.0012446, -0.002221, 6.9105e-06, 0.0001942, 5.7827e-06, -1.0408e-05, -9.0964e-07, 5.0373e-07, -1.2695e-08, -4.0152e-10, -6.1154e-10),
    2: (-12.1519, 0.013757, 0.022351, -0.00091357, -0.0016875, -0.00013116, 5.0747e-05, 5.7035e-06, 5.5741e-06, 2.0172e-06, -1.1054e-06, -3.2257e-09, -3.735e-09, 5.43e-09),
    10: (0.0, 0.0, 0.021451, 0.0, 0.0085464, 0.0, -0.01914, 0.0, 0.010442, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.026923, 0.0, 0.014408, 0.0, -0.020823, 0.0, 0.0077238, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.167, 0.6188, 1.491),  # 1
    (-12.0767, 1.8009, None),
    (-20.4515, 0.2588, 1.7859),
    (2.7509, 7.2527, None),
    (14.5745, 0.2914, 1.84666),  # 5
    (-14.6256, 2.9205, None),
    (INF, 0.9788, None),
    (INF, 0.3049, None),
    (INF, 1.1251, None),
    (-3.7539, 0.2588, 1.51007),  # 10
    (-3.3613, 0.1398, None),
    (-26.8625, 0.5693, 1.51823),
    (-1.7308, 0.1125, 1.79952),
    (2.3438, 0.9314, 1.48749),
    (-3.0025, 0.0225, None),  # 15
    (6.4627, 1.0341, 1.48749),
    (-2.4819, 1.1172, None),
    (INF, 2.7001, 1.80518),
    (INF, 4.0007, 1.61272),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289270B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["image"] = focus(lens)
print(json.dumps(out))
