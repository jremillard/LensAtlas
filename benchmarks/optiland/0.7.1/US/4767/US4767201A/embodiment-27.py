"""Camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    7: (4.3892e-06, 0.000469011, 0.0, -1.53283e-06, -8.96344e-09, -4.15499e-10, -2.50827e-12, -4.36034e-15, 1.85093e-16, 4.27796e-18),
    9: (-0.428431, 0.00038017, 0.0, 9.76514e-08, -4.42657e-08, -6.77506e-10, -9.33013e-12, -1.06698e-13, 0.0, -1.09735e-17),
    10: (-0.644648, 0.00288343, 0.0, 9.90432e-07, 0.0, -5.81352e-10, 0.0, -8.62134e-13, 0.0, -3.56286e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.646, 8.33, 1.62041),  # 1
    (48.411, 3.23, None),
    (-53.113, 1.67, 1.84666),
    (43.749, 0.81, None),
    (52.291, 6.17, 1.72825),  # 5
    (-48.136, 0.33, None),
    (-3793.085, 2.67, 1.492),
    (-88.287, 21.79, None),
    (-14.473, 2.67, 1.492),
    (-19.401, 47.88, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-27")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
