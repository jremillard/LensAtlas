"""Camera lens, 10 elements, 40 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d20
    1: (INF, 1.0, 13.66598, 38.999887),
    2: (47.5259, 9.05875, 8.22089, 44.44494),
    3: (5.859, 16.14621, 4.4848, 48.18106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (4.4028, -3.54778e-05, -1.19811e-07, 6.25359e-10, -5.81834e-12),
    9: (61.7848, -2.809e-05, 7.0281e-08, -1.61839e-09, 1.05385e-11),
}  # fmt: skip


def rows(d6, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (21.8201, 4.5, 1.79504),  # 1
        (33.9496, 1.0, None),
        (30.3963, 2.0, 1.743997),
        (13.0095, 6.0, None),
        (-134.2675, 1.5, 1.620411),  # 5
        (34.2828, d6, None),
        (30.0455, 3.0, 1.62299),
        (-831.3457, 6.7884, None),
        (-103.8283, 5.0, 1.7725),
        (-12.4216, 1.0, 1.66446),  # 10
        (290.6485, d11, None),
        (INF, 2.0, None),
        (-48.4187, 3.0, 1.5168),
        (-27.6028, 0.2717, None),
        (77.0555, 4.0, 1.49782),  # 15
        (-38.4386, 11.737, None),
        (32.4189, 1.5, 1.75692),
        (22.4877, 2.0, None),
        (-119.4108, 2.0, 1.48749),
        (-36.8363, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8625209B2/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
