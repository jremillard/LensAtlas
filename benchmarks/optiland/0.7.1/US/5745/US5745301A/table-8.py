"""Small zoom lens for an electronic camera, 4-8 mm, F/1.8-2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 0.2  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (7.844, 0.384, 3.11468),
    2: (2.847, 5.38, 3.11493),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.0, 0.0047387, 0.00020774, 4.0578e-05, -1.7764e-06, -2.9975e-07, 6.5544e-08),
    3: (0.0, -0.00049014, -7.3601e-05, -1.6738e-07, -9.227e-07, -1.8249e-07, 6.9122e-08),
    6: (0.0, -0.0016121, 8.8969e-05, -4.9125e-05, -5.4489e-06, 1.2664e-07, -2.1226e-08),
    7: (-1.0, -0.0017529, 4.6796e-05, 3.3765e-05, 4.3332e-06, 7.0086e-08, 2.8772e-08),
    8: (-1.0, 0.001798, 0.00023259, 1.4868e-05, 1.5478e-06, 6.0858e-07, 5.8231e-08),
    9: (0.0, 0.0047626, -0.00028658, 2.9452e-05, 1.0259e-05, -7.7642e-08, -3.8091e-07),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (8.4213, 4.14796, 1.5901),  # 1
        (2.5363, d2, None),
        (6.4257, 3.63, 1.49354),
        (INF, 1.87, 1.49354),
        (-5.374, d5, None),  # 5
        (4.9351, 2.62, 1.49354),
        (-2.6931, 0.02, None),
        (-2.485, 1.45, 1.5901),
        (14.9612, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5745301A/table-8")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
