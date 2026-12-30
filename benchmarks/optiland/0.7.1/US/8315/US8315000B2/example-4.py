"""Miniature camera lens, 4 elements, 4.74 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-19.9996, -0.0273576, -0.00585376, -0.00569809, 0.00140914, 0.0),
    3: (0.894189, 0.000335912, 0.00492997, -0.00222157, 0.000439993, 0.0),
    4: (-5.65474, -0.0323668, 0.0153147, -0.00101472, -0.000123208, 0.0),
    5: (-3.39895, -0.011023, 0.00602376, 0.000353249, -8.9471e-05, 0.0),
    6: (-0.966898, 0.0292377, -0.0115388, 0.00216238, -0.000345669, 0.0),
    7: (-3.35097, -0.0229811, 0.00334138, -0.000342837, -7.7101e-05, 1.5376e-05),
    8: (-3.46863, -0.0394713, 0.00657952, -0.000997574, 0.000114879, -5.723e-06),
    9: (-4.41463, -0.022825, 0.00378798, -0.00056335, 4.5717e-05, -1.514e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (9.968, 1.2, 1.5891),
    (-2.407, 0.1, None),
    (4.29, 0.5, 1.8331),
    (2.037, 1.04, None),  # 5
    (-3.586, 1.29, 1.53175),
    (-1.391, 0.1, None),
    (3.542, 0.89, 1.53175),
    (1.224, 1.0, None),
    (INF, 0.1, 1.5163),  # 10
    (INF, 0.63, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8315000B2/example-4")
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
