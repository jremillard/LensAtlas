"""Magnifier with relay for a head-worn display, 14.9943 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.356e-05, -2.4581e-07, 1.6628e-11, 2.4275e-12, 6.5109e-15, -3.4614e-17),
    5: (0.0, -1.0887e-06, 1.4577e-10, 2.6397e-12, 2.2942e-15, -3.7671e-18, 6.4132e-22),
    7: (-3.0, 8.9328e-06, -1.1283e-07, 9.5436e-10, 1.5455e-12, -7.9841e-14, -1.9438e-15),
    8: (0.0, 2.329e-06, -9.3499e-07, 6.8544e-09, 8.7586e-11, -1.9058e-13, -1.3501e-14),
    10: (4.9135, -0.00086303, 2.0708e-06, 2.9765e-08, -5.0935e-11, -4.2623e-12, -9.3135e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 20.0, None),  # 1
    (-22.9729, 8.0, 1.49354),
    (-15.6086, 53.09448, None),
    (120.5446, 15.0, 1.49354),
    (-42.4406, 106.6894, None),  # 5
    (15.2105, 11.0, 1.49354),
    (-18.5372, 1.38349, None),
    (-18.1925, 2.0, 1.59495),
    (-80.3247, 15.63746, None),
    (66.3315, 5.0, 1.49354),  # 10
    (-11.3889, 7.35031, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677797A/table-1")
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
