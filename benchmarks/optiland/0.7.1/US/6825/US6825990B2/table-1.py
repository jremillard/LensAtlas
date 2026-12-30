"""Zoom lens, 25 elements, 1 to 21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.05  # no value depends on it

POSITIONS = {  # d11, d20, d23, d44
    1: (0.09, 7.14, 0.62, 0.9638481),
    2: (3.06, 3.74, 1.06, 0.956348),
    3: (4.71, 1.8, 1.34, 0.9595391),
    4: (6.58, 0.45, 0.82, 0.9595734),
    5: (6.85, 0.7, 0.22, 0.9735421),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (8.589, -6.08e-05, 0.004141, -0.000219, -0.0005492, -0.0001086, 0.0001667, 0.0002765, -0.0001047, -0.0001157, 4.778e-05),
}  # fmt: skip


def rows(d11, d20, d23, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (-27.3632, 0.2308, 1.73234),  # 1
        (27.3632, 0.7159, None),
        (71.3705, 0.2308, 1.81264),
        (12.9897, 1.9149, 1.43985),
        (-20.855, 0.0192, None),  # 5
        (22.4921, 1.0621, 1.62033),
        (-44.2413, 0.8682, None),
        (13.6623, 1.3612, 1.49845),
        (-38.6827, 0.0192, None),
        (8.5777, 0.8358, 1.73234),  # 10
        (20.4377, d11, None),
        (17.4102, 0.0897, 1.88815),
        (1.8153, 0.7775, None),
        (-16.8508, 0.8569, 1.81643),
        (-1.7598, 0.0897, 1.82017),  # 15
        (6.2738, 0.0207, None),
        (3.0458, 0.7632, 1.5343),
        (-3.7054, 0.0339, None),
        (-3.3339, 0.0897, 1.83945),
        (-33.1779, d20, None),  # 20
        (-3.6233, 0.0897, 1.74678),
        (5.8983, 0.359, 1.85504),
        (-168.4231, d23, None),
        (INF, 0.1667, None),
        (140.3963, 0.5587, 1.66152),  # 25
        (-4.4981, 0.0192, None),
        (10.3658, 0.313, 1.51825),
        (-3371.7949, 0.0192, None),
        (11.9041, 0.8686, 1.51825),
        (-4.1625, 0.2308, 1.83932),  # 30
        (-26.2383, 4.5128, None),
        (7.8669, 0.8029, 1.51825),
        (-6.744, 0.2219, None),
        (-12.6572, 0.2308, 1.83945),
        (4.1168, 0.7369, 1.51977),  # 35
        (-11.6979, 0.5637, None),
        (7.9839, 0.8684, 1.48915),
        (-3.8229, 0.2308, 1.83932),
        (-45.5666, 0.0192, None),
        (6.8645, 0.5644, 1.52033),  # 40
        (-9.4753, 0.5769, None),
        (INF, 3.8462, 1.60718),
        (INF, 2.0769, 1.51825),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6825990B2/table-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
