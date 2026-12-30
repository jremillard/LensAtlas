"""Lithography lens for the i-line, 1:1, large field, design N336a. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.3655  # um
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 55.489  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.556817e-07, -3.056346e-11, 1.29767e-15, 8.491171e-20, -1.895677e-23, 1.221464e-27),
    3: (0.0, -7.751526e-08, 2.390564e-11, -2.332133e-15, 1.084662e-19, -2.29516e-24, 1.168621e-29),
    12: (0.0, 1.152818e-07, 1.738212e-12, 3.881138e-16, -6.298423e-20, 1.244399e-23, -1.244426e-27),
    15: (0.0, 1.106397e-07, 2.636125e-12, 2.560794e-17, 5.839551e-21, -2.068605e-24, 2.626725e-28),
    35: (0.0, -1.106397e-07, -2.636125e-12, -2.560794e-17, -5.839551e-21, 2.068605e-24, -2.626725e-28),
    38: (0.0, -1.152818e-07, -1.738212e-12, -3.881138e-16, 6.298423e-20, -1.244399e-23, 1.244426e-27),
    47: (0.0, 7.751526e-08, -2.390564e-11, 2.332133e-15, -1.084662e-19, 2.29516e-24, -1.168621e-29),
    49: (0.0, -1.556817e-07, 3.056346e-11, -1.29767e-15, -8.491171e-20, 1.895677e-23, -1.221464e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-200.653, 6.999, 1.474477),  # 1
    (-1010.698, 13.566, None),
    (981.347, 46.056, 1.474477),
    (-211.18, 1.0, None),
    (723.111, 31.131, 1.579164),  # 5
    (-390.169, 10.634, None),
    (226.903, 24.328, 1.619068),
    (1049.072, 18.797, None),
    (147113.888, 7.0, 1.474477),
    (129.093, 65.38, None),  # 10
    (-295.363, 12.745, 1.474477),
    (-149.865, 31.821, None),
    (-148.623, 6.999, 1.474477),
    (211.535, 29.11, None),
    (-670.286, 15.987, 1.474477),  # 15
    (-225.414, 19.748, None),
    (-98.051, 6.999, 1.619068),
    (1454.493, 6.703, None),
    (-4835.846, 31.764, 1.474477),
    (-146.129, 1.0, None),  # 20
    (-1139.947, 25.367, 1.474477),
    (-196.15, 1.0, None),
    (1706.555, 27.385, 1.474477),
    (-243.157, 2.999, None),
    (INF, 2.999, None),  # 25
    (243.157, 27.385, 1.474477),
    (-1706.555, 1.0, None),
    (196.15, 25.367, 1.474477),
    (1139.947, 1.0, None),
    (146.129, 31.764, 1.474477),  # 30
    (4835.846, 6.703, None),
    (-1454.493, 6.999, 1.619068),
    (98.051, 19.748, None),
    (225.414, 15.987, 1.474477),
    (670.286, 29.11, None),  # 35
    (-211.535, 6.999, 1.474477),
    (148.623, 31.821, None),
    (149.865, 12.745, 1.474477),
    (295.363, 65.38, None),
    (-129.093, 7.0, 1.474477),  # 40
    (-147113.888, 18.797, None),
    (-1049.072, 24.328, 1.619068),
    (-226.903, 10.634, None),
    (390.169, 31.131, 1.579164),
    (-723.111, 1.0, None),  # 45
    (211.18, 46.056, 1.474477),
    (-981.347, 13.566, None),
    (1010.698, 6.999, 1.474477),
    (200.653, 55.489, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12743022B2/table-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
