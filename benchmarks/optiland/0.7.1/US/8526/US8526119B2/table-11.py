"""Zoom lens, 9 elements, 4.59 to 13.38 mm, f/3.48 to 4.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16
    1: (0.351, 4.811, 4.728, 1.374),
    2: (2.877, 2.285, 2.799, 3.303),
    3: (4.812, 0.35, 0.588, 5.514),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000174626, 1.12437e-05, -1.6313e-06, 1.42745e-07),
    6: (0.0, 4.4571e-05, 1.28589e-05, -1.46871e-06, 1.40208e-07),
    12: (0.0, -0.000940814, -0.000258808, 7.86859e-05, -8.24435e-06),
    13: (0.0, 0.000406094, -0.00025795, 7.86552e-05, -8.19287e-06),
    15: (0.0, -3.10108e-06, 8.21332e-05, -2.41434e-05, 3.50987e-06),
    16: (0.0, 0.000653024, 0.000136385, -4.32446e-05, 5.8126e-06),
    17: (0.0, 0.000389439, 0.00031668, -0.000109023, 1.69552e-05),
    18: (0.0, 0.00141938, 0.000448397, -0.000151077, 2.27742e-05),
}  # fmt: skip


def rows(d6, d11, d14, d16):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (23.363, 0.52, 1.94595),  # 1
        (6.8, 1.241, None),
        (INF, 5.9, 1.883),
        (INF, 0.2, None),
        (8.534, 1.489, 1.75501),  # 5
        (-18.719, d6, None),
        (103.282, 0.38, 1.83481),
        (5.289, 0.628, None),
        (-11.41, 0.33, 1.83481),
        (6.87, 0.769, 1.94595),  # 10
        (39.797, d11, None),
        (5.838, 1.112, 1.4971),
        (-17.386, 0.67, None),
        (INF, d14, None),
        (8.999, 0.98, 1.4971),  # 15
        (-13.071, d16, None),
        (10.906, 1.19, 1.4971),
        (-8.197, 0.642, None),
        (-6.85, 0.4, 1.94595),
        (16.108, 3.87, None),  # 20
        (INF, 0.8, 1.5168),
        (INF, 0.9, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526119B2/table-11")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
