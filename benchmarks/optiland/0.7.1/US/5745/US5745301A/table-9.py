"""Small zoom lens for an electronic camera, 4-8 mm, F/1.8-2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (6.974, 0.311, 1.76484),
    2: (2.269, 5.016, 1.76473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00010654, -1.6347e-06, 4.8346e-08, -4.1311e-10, -6.4586e-13, 2.5285e-14),
    3: (0.0, -0.001651, 0.00022595, -8.7853e-05, 3.8498e-06, 9.6269e-07, -7.2923e-08),
    4: (0.0, -0.0011892, -0.00019645, 0.00011723, -9.3873e-06, -2.5734e-06, 2.9434e-07),
    6: (0.0, -0.0038633, -0.00045747, 2.0174e-05, -3.203e-06, -1.0994e-06, -9.8583e-08),
    7: (0.0, -0.0014714, -0.00016908, -7.8496e-05, -6.8306e-06, -2.5379e-07, 1.0984e-07),
    8: (0.0, -0.0014714, 0.00016908, 7.8496e-05, 6.8306e-06, 2.5379e-07, -1.0984e-07),
    9: (0.0, 0.0038633, 0.00045747, -2.0174e-05, 3.203e-06, 1.0994e-06, 9.8583e-08),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (15.7205, 7.27585, 1.59495),  # 1
        (3.2659, d2, None),
        (6.2738, 4.20811, 1.49354),
        (-5.3778, 1.73, None),
        (INF, d5, None),  # 5
        (3.608, 1.44262, 1.49354),
        (5.4227, 1.16042, None),
        (-5.4227, 1.44262, 1.49354),
        (-3.608, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5745301A/table-9")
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
