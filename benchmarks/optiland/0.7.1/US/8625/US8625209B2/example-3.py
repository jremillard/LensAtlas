"""Camera lens, 9 elements, 40 mm, f/2.88. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d11, d18
    1: (INF, 1.18314, 16.51911, 46.008324),
    2: (44.4385, 9.52138, 10.89505, 48.689304),
    3: (2.9546, 17.27378, 6.76689, 50.032541),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.6913, -4.44731e-05, 1.55016e-08, -8.34543e-10, 4.47883e-13),
    9: (70.6641, -4.22998e-05, 1.07281e-07, -3.85959e-09, 2.63986e-11),
}  # fmt: skip


def rows(d6, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (24.1863, 6.0, 1.79504),  # 1
        (58.875, 1.0, None),
        (68.1995, 2.0, 1.743997),
        (13.4885, 5.0, None),
        (-387.597, 1.5, 1.620411),  # 5
        (31.0506, d6, None),
        (24.5747, 3.0, 1.62299),
        (471.9307, 6.9485, None),
        (-112.8792, 5.0, 1.7725),
        (-11.0458, 2.0, 1.66446),  # 10
        (205.9194, d11, None),
        (INF, 2.0, None),
        (-248.9403, 3.5, 1.5168),
        (-27.1694, 0.2717, None),
        (61.5115, 3.5, 1.49782),  # 15
        (-55.2687, 3.9511, None),
        (23.7808, 1.5, 1.75692),
        (17.8693, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8625209B2/example-3")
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
